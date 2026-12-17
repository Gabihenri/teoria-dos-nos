#!/usr/bin/env python3
"""AH.7.463: exact real perturbation intervals preserving the complete MST family."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456", HERE / "verify_stage583cz3ah7_456_all_edge_response_classes.py"
)
AH456 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH456)


def _key(record):
    return tuple(sorted(tuple(edge) for edge in record["tree"]))


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    base_cost = min(r["primary"] for r in records)
    base_msts = [r for r in records if r["primary"] == base_cost]
    base_family = {_key(r) for r in base_msts}
    result = []

    for edge in sorted(weights):
        membership = {edge in r["tree"] for r in base_msts}
        if len(membership) != 1:
            result.append({
                "edge": list(edge),
                "baseline_weight": weights[edge],
                "baseline_mst_membership": "mixed",
                "primary_stability_interval": {"lower": 0, "upper": 0, "endpoints": "closed singleton"},
                "positive_perturbation_interval_after_weight_constraint": None,
                "reason": "baseline MST family contains trees both with and without this edge",
            })
            continue

        in_all = membership == {True}
        lower = None
        upper = None
        lower_trees = []
        upper_trees = []
        constraints_count = 0
        for record in records:
            if _key(record) in base_family:
                continue
            gap = record["primary"] - base_cost
            if gap <= 0:
                raise AssertionError("non-MST tree must have strictly positive baseline gap")
            indicator_difference = int(edge in record["tree"]) - int(in_all)
            if indicator_difference == 1:
                constraints_count += 1
                bound = -gap
                if lower is None or bound > lower:
                    lower = bound
                    lower_trees = [record["tree"]]
                elif bound == lower:
                    lower_trees.append(record["tree"])
            elif indicator_difference == -1:
                constraints_count += 1
                bound = gap
                if upper is None or bound < upper:
                    upper = bound
                    upper_trees = [record["tree"]]
                elif bound == upper:
                    upper_trees.append(record["tree"])

        if lower is not None and upper is not None and lower >= upper:
            raise AssertionError("empty stability interval contradicts delta=0 stability")
        positive_lower = max(x for x in (lower, -weights[edge]) if x is not None)
        additive_secondary = not in_all
        result.append({
            "edge": list(edge),
            "baseline_weight": weights[edge],
            "baseline_mst_membership": "in every baseline MST" if in_all else "absent from every baseline MST",
            "primary_stability_interval": {
                "lower": lower,
                "upper": upper,
                "lower_open": lower is not None,
                "upper_open": upper is not None,
                "description": f"{'(' + str(lower) if lower is not None else '(-infinity'}, {str(upper) + ')' if upper is not None else 'infinity)' }",
            },
            "positive_perturbation_interval_after_weight_constraint": {
                "lower": positive_lower,
                "upper": upper,
                "lower_open": True,
                "upper_open": upper is not None,
            },
            "secondary_response_is_additive_delta": additive_secondary,
            "secondary_minimum_formula_on_interval": "124 + delta" if additive_secondary else None,
            "constraints_count": constraints_count,
            "critical_constraints": [{"side": "lower", "bound": lower, "trees": [[list(e) for e in tree] for tree in lower_trees]} if lower is not None else None, {"side": "upper", "bound": upper, "trees": [[list(e) for e in tree] for tree in upper_trees]} if upper is not None else None],
        })

    return {
        "vertices": len(vertices),
        "edge_count": len(weights),
        "baseline": {"mst_cost": base_cost, "mst_count": len(base_msts), "secondary_minimum": baseline["secondary_minimum"]},
        "edge_stability_intervals": result,
        "edges_absent_from_all_baseline_msts": [
            row["edge"] for row in result if row["baseline_mst_membership"] == "absent from every baseline MST"
        ],
        "edges_with_nontrivial_positive_additive_interval": [
            row["edge"] for row in result
            if row.get("secondary_response_is_additive_delta")
            and row.get("positive_perturbation_interval_after_weight_constraint")
        ],
        "scope": "Exact real-delta interval derived from all spanning-tree primary-cost inequalities; endpoints are open when they correspond to a competing tree tying the baseline MST family. Positive weights are imposed separately.",
        "interpretation_limit": "This is a stability result for the auxiliary weighted graph and its spanning-tree hierarchy, not a knot/link equivalence criterion or topological invariant.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
