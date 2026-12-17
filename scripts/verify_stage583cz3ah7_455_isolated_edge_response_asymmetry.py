#!/usr/bin/env python3
"""AH.7.455: compare isolated response profiles of edges (0,1) and (2,3)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH425 = load("ah7455_ah7425", "verify_stage583cz3ah7_425_single_edge_sensitivity.py")
AH426 = load("ah7455_ah7426", "verify_stage583cz3ah7_426_single_edge_sensitivity.py")
EDGE_01, EDGE_23 = (0, 1), (2, 3)


def signature(row):
    trees = tuple(sorted(
        tuple(sorted(tuple(map(int, edge)) for edge in tree))
        for tree in row["selected_trees"]
    ))
    return (
        int(row["mst_cost"]),
        int(row["mst_count"]),
        int(row["secondary_minimum"]),
        int(row["secondary_minimizer_count"]),
        trees,
    )


def compare_profiles(left, right):
    """Compare complete isolated lexicographic outcomes at a common delta."""
    a, b = signature(left), signature(right)
    return {
        "equal_full_signature": a == b,
        "equal_mst_cost": a[0] == b[0],
        "equal_mst_count": a[1] == b[1],
        "equal_secondary_minimum": a[2] == b[2],
        "equal_secondary_minimizer_count": a[3] == b[3],
        "equal_selected_trees": a[4] == b[4],
        "edge_01_signature": a,
        "edge_23_signature": b,
    }


def verify():
    one = AH425.verify()
    two = AH426.verify()
    if one["baseline"] != two["baseline"]:
        raise AssertionError("AH.425 and AH.426 baseline outcomes disagree")

    profiles = {}
    for delta, result in ((-1, one), (1, one), (-2, two), (2, two)):
        for edge in (EDGE_01, EDGE_23):
            matches = [
                row for row in result["scenarios"]
                if tuple(row["perturbed_edge"]) == edge and int(row["delta"]) == delta
            ]
            if len(matches) != 1:
                raise AssertionError(f"expected one isolated profile for edge {edge}, delta {delta}; found {len(matches)}")
            profiles[(edge, delta)] = matches[0]

    comparisons = []
    for delta in (-2, -1, 1, 2):
        left, right = profiles[(EDGE_01, delta)], profiles[(EDGE_23, delta)]
        comparison = compare_profiles(left, right)
        comparisons.append({
            "delta": delta,
            "edge_01": {
                "new_weight": left["new_weight"],
                "mst_cost": left["mst_cost"],
                "mst_count": left["mst_count"],
                "secondary_minimum": left["secondary_minimum"],
                "secondary_minimizer_count": left["secondary_minimizer_count"],
                "selected_trees": left["selected_trees"],
            },
            "edge_23": {
                "new_weight": right["new_weight"],
                "mst_cost": right["mst_cost"],
                "mst_count": right["mst_count"],
                "secondary_minimum": right["secondary_minimum"],
                "secondary_minimizer_count": right["secondary_minimizer_count"],
                "selected_trees": right["selected_trees"],
            },
            **{k: v for k, v in comparison.items() if k.startswith("equal_")},
        })

    return {
        "edges_compared": [list(EDGE_01), list(EDGE_23)],
        "baseline": one["baseline"],
        "common_deltas": [-2, -1, 1, 2],
        "comparisons": comparisons,
        "full_signature_equal_count": sum(row["equal_full_signature"] for row in comparisons),
        "full_signature_different_count": sum(not row["equal_full_signature"] for row in comparisons),
        "scope": (
            "Finite comparison of isolated perturbation profiles for two named edges "
            "under integer deltas -2,-1,+1,+2, using AH.425 and AH.426 enumerations. "
            "Differences are descriptive for this weighted graph and do not establish "
            "causality, edge-equivalence classes, or a topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
