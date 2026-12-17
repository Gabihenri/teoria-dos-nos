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
AH420 = AH425.AH420
AH421 = AH425.AH421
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


def _baseline_weights():
    coherence = AH420.AH411.verify()
    atlas = AH420.AH414.verify()
    vertices = sorted(item["tree_index"] for item in atlas["rooted_paths"])
    weights = {}
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        weights[tuple(sorted((a, b)))] = len(AH420.AH414._oriented_path(item, a, b))
    baseline = AH425._enumerate(vertices, weights)
    selected_base = {tuple(edge) for edge in AH421.verify()["selected_tree_edges"]}
    if baseline["mst_cost"] != 15 or baseline["mst_count"] != 2:
        raise AssertionError("baseline disagrees with AH.419")
    if baseline["secondary_minimum"] != 124 or baseline["secondary_minimizer_count"] != 1:
        raise AssertionError("baseline disagrees with AH.421")
    return vertices, weights, baseline, selected_base


def isolated_profile(vertices, weights, selected_base, edge, delta):
    changed = dict(weights)
    changed[edge] += delta
    if changed[edge] <= 0:
        raise AssertionError(f"nonpositive perturbed weight for edge {edge}, delta {delta}")
    result = AH425._enumerate(vertices, changed)
    winners = [tuple(tuple(item) for item in tree) for tree in result["selected_trees"]]
    return {
        "perturbed_edge": list(edge),
        "delta": delta,
        "new_weight": changed[edge],
        **result,
        "selected_baseline_tree_unchanged": (
            len(winners) == 1 and set(winners[0]) == selected_base
        ),
    }


def verify():
    vertices, weights, baseline, selected_base = _baseline_weights()
    profiles = {
        (edge, delta): isolated_profile(vertices, weights, selected_base, edge, delta)
        for edge in (EDGE_01, EDGE_23)
        for delta in (-2, -1, 1, 2)
    }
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
            **{key: value for key, value in comparison.items() if key.startswith("equal_")},
        })
    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "edges_compared": [list(EDGE_01), list(EDGE_23)],
        "baseline": baseline,
        "common_deltas": [-2, -1, 1, 2],
        "comparisons": comparisons,
        "full_signature_equal_count": sum(row["equal_full_signature"] for row in comparisons),
        "full_signature_different_count": sum(not row["equal_full_signature"] for row in comparisons),
        "scope": (
            "Exact exhaustive spanning-tree enumeration for eight isolated perturbations "
            "of two named edges in the finite weighted graph. The implementation reuses "
            "AH.425's enumerator and reconstructs only the requested edge/delta profiles, "
            "rather than rerunning every perturbation in AH.425 and AH.426. Differences "
            "are descriptive and establish no causality, edge-equivalence class, or "
            "topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
