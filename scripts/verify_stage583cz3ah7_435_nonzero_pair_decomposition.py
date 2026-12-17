#!/usr/bin/env python3
"""AH.7.435: auditable pair-level decomposition of all nonzero scalar residuals."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = load("ah7429_for_435", "verify_stage583cz3ah7_429_interaction_residuals.py")
AH434 = load("ah7434_for_435", "verify_stage583cz3ah7_434_full_directional_census.py")


def canonical_pair_and_deltas(edges, deltas):
    ordered = sorted(
        (tuple(sorted(edge)), delta)
        for edge, delta in zip(edges, deltas)
    )
    return tuple(item[0] for item in ordered), tuple(item[1] for item in ordered)


def direction_label(deltas):
    return "".join("+" if value > 0 else "-" for value in deltas)


def decompose_nonzero_pairs(records):
    grouped = defaultdict(list)
    for row in records:
        pair, deltas = canonical_pair_and_deltas(row["edges"], row["deltas"])
        grouped[pair].append({
            "direction": direction_label(deltas),
            "deltas": list(deltas),
            "mst_cost_interaction": row["mst_cost_interaction"],
            "secondary_interaction": row["secondary_interaction"],
        })

    profiles = []
    for pair, rows in sorted(grouped.items()):
        rows.sort(key=lambda row: row["deltas"])
        nonzero = [
            row for row in rows
            if row["mst_cost_interaction"] != 0 or row["secondary_interaction"] != 0
        ]
        if not nonzero:
            continue
        geometry = AH434.pair_geometry(pair)
        profiles.append({
            "edges": [list(edge) for edge in pair],
            "pair_type": geometry["type"],
            "geometry": geometry,
            "valid_scenarios": len(rows),
            "nonzero_scenarios": len(nonzero),
            "nonzero_by_direction": dict(sorted(Counter(
                row["direction"] for row in nonzero
            ).items())),
            "nonzero_records": nonzero,
            "cost_nonzero_count": sum(
                row["mst_cost_interaction"] != 0 for row in nonzero
            ),
            "secondary_nonzero_count": sum(
                row["secondary_interaction"] != 0 for row in nonzero
            ),
        })

    return {
        "distinct_pairs_with_nonzero_residuals": len(profiles),
        "nonzero_scenarios": sum(p["nonzero_scenarios"] for p in profiles),
        "pair_type_counts": dict(sorted(Counter(
            p["pair_type"] for p in profiles
        ).items())),
        "profiles": profiles,
        "scope": (
            "Exact pair-level audit of scalar residuals from AH.7.429 over all valid "
            "two-edge +/-1 perturbations. Geometry is measured relative to AH.421. "
            "Descriptive finite computation only; no causal, probabilistic, universal, "
            "or topological-invariant conclusion."
        ),
    }


def verify():
    census = AH429.verify()
    result = decompose_nonzero_pairs(census["records"])
    if result["nonzero_scenarios"] != 15 or result["distinct_pairs_with_nonzero_residuals"] != 8:
        raise AssertionError("AH.7.435 pair decomposition disagrees with AH.7.429/AH.7.434")
    result["valid_scenarios"] = census["valid_scenarios"]
    result["candidate_scenarios"] = census["candidate_scenarios"]
    result["excluded_scenarios"] = census["excluded_scenarios"]
    return result


if __name__ == "__main__":
    print(verify())
