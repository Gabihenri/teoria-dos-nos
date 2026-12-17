#!/usr/bin/env python3
"""AH.7.462: classify additive response mechanisms on every edge."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456", HERE / "verify_stage583cz3ah7_456_all_edge_response_classes.py"
)
AH456 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH456)
AH425 = AH456.AH425
DELTAS = (-3, -2, -1, 1, 2, 3)


def _tree_key(record):
    return tuple(sorted(tuple(edge) for edge in record["tree"]))


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    base_cost = min(r["primary"] for r in records)
    base_msts = [r for r in records if r["primary"] == base_cost]
    base_family = {_tree_key(r) for r in base_msts}
    base_scores = sorted(r["secondary"] for r in base_msts)
    edge_profiles = []

    for edge in sorted(weights):
        profiles = []
        admissible = []
        for delta in DELTAS:
            new_weight = weights[edge] + delta
            if new_weight <= 0:
                continue
            admissible.append(delta)
            candidates = [
                (r["primary"] + (delta if edge in r["tree"] else 0), r)
                for r in records
            ]
            min_cost = min(cost for cost, _ in candidates)
            mst_records = [r for cost, r in candidates if cost == min_cost]
            family = {_tree_key(r) for r in mst_records}
            coefficients = sorted(r["coefficients"][edge] for r in mst_records)
            scores = sorted(
                r["secondary"] + delta * r["coefficients"][edge]
                for r in mst_records
            )
            changed = dict(weights)
            changed[edge] = new_weight
            direct_scores = sorted(
                AH425._cycle_score(vertices, changed, r["tree"])
                for r in mst_records
            )
            if scores != direct_scores:
                raise AssertionError(f"sensitivity identity failed for {edge}, delta={delta}")
            profiles.append({
                "delta": delta,
                "new_weight": new_weight,
                "mst_cost": min_cost,
                "mst_count": len(mst_records),
                "mst_family_unchanged": family == base_family,
                "edge_absent_from_every_mst": all(edge not in r["tree"] for r in mst_records),
                "secondary_coefficients": coefficients,
                "all_secondary_scores": scores,
                "direct_recomputation_matches": True,
            })

        additive_deltas = [
            p["delta"] for p in profiles
            if p["mst_family_unchanged"]
            and p["edge_absent_from_every_mst"]
            and set(p["secondary_coefficients"]) == {1}
            and p["all_secondary_scores"] == sorted(x + p["delta"] for x in base_scores)
        ]
        stable_deltas = [p["delta"] for p in profiles if p["mst_family_unchanged"]]
        edge_profiles.append({
            "edge": list(edge),
            "baseline_weight": weights[edge],
            "admissible_deltas": admissible,
            "profiles": profiles,
            "family_stable_deltas": stable_deltas,
            "additive_response_deltas": additive_deltas,
            "fully_additive_on_admissible_domain": additive_deltas == admissible,
        })

    additive_edges = [
        row["edge"] for row in edge_profiles
        if row["fully_additive_on_admissible_domain"]
    ]
    return {
        "vertices": len(vertices),
        "edge_count": len(weights),
        "deltas_requested": list(DELTAS),
        "baseline": {
            "mst_cost": base_cost,
            "mst_count": len(base_msts),
            "all_secondary_scores": base_scores,
        },
        "edge_profiles": edge_profiles,
        "fully_additive_edges": additive_edges,
        "fully_additive_edge_count": len(additive_edges),
        "partially_additive_edges": [
            {"edge": row["edge"], "deltas": row["additive_response_deltas"]}
            for row in edge_profiles
            if row["additive_response_deltas"]
            and not row["fully_additive_on_admissible_domain"]
        ],
        "no_additive_delta_edges": [
            row["edge"] for row in edge_profiles
            if not row["additive_response_deltas"]
        ],
        "scope": (
            "Exact exhaustive spanning-tree enumeration on the finite weighted graph. "
            "The additive criterion requires unchanged complete primary MST family, "
            "the perturbed edge absent from every such MST, unit secondary coefficient "
            "on every primary MST, and a uniform delta shift of all secondary scores. "
            "Only the stated admissible integer perturbations are covered."
        ),
        "interpretation_limit": (
            "This classifies a combinatorial response of the auxiliary weighted graph; "
            "it is not a knot/link equivalence test or a topological invariant."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
