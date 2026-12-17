#!/usr/bin/env python3
"""AH.7.476: reduce signed cut sensitivity to a difference of raw bipartite edge counts."""
import importlib.util
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7472", HERE / "verify_stage583cz3ah7_472_all_exchange_cut_updates.py"
)
AH472 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH472)
AH466 = AH472.AH466
AH456 = AH466.AH456


def _crosses_cut(edge, components):
    a, b = edge
    ai = next(i for i, part in enumerate(components) if a in part)
    bi = next(i for i, part in enumerate(components) if b in part)
    return ai != bi


def _between_count(edges, left, right):
    return sum(
        1 for a, b in edges
        if (a in left and b in right) or (b in left and a in right)
    )


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    profile = Counter()
    delta_histogram = Counter()
    signs = Counter()
    witnesses = 0
    max_wb = max_uw = 0
    tree_crossing_checks = 0
    fundamental_cut_checks = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                parts = AH472._components(vertices, tree, {retained, removed})
                endpoints = set(removed)
                fragments = [part for part in parts if part & endpoints]
                opposite = [part for part in parts if part not in fragments]
                if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
                    raise AssertionError("Expected components U, W, B after deleting e and f")
                b_side = opposite[0]
                f_cut_parts = AH472._components(vertices, tree, {removed})

                for w_side, u_side in ((fragments[0], fragments[1]),
                                       (fragments[1], fragments[0])):
                    # In this orientation e joins U--B and f joins U--W.
                    if not any(
                        (a in u_side and b in b_side) or (b in u_side and a in b_side)
                        for a, b in (retained,)
                    ):
                        continue
                    for inserted in sorted(edge_set - tree):
                        if not (
                            (inserted[0] in w_side and inserted[1] in b_side)
                            or (inserted[1] in w_side and inserted[0] in b_side)
                        ):
                            continue

                        tree_uw = _between_count(tree, u_side, w_side)
                        tree_wb = _between_count(tree, w_side, b_side)
                        if tree_uw != 1 or tree_wb != 0:
                            raise AssertionError(
                                f"Unexpected tree boundary counts: UW={tree_uw}, WB={tree_wb}"
                            )
                        tree_crossing_checks += 1

                        raw_wb = _between_count(edge_set, w_side, b_side)
                        raw_uw = _between_count(edge_set, u_side, w_side)
                        predicted = raw_wb - raw_uw
                        new_tree = tree - {removed} | {inserted}
                        if len(new_tree) != len(vertices) - 1 or not _crosses_cut(inserted, f_cut_parts):
                            raise AssertionError("Candidate does not satisfy the fundamental-cut exchange criterion")
                        fundamental_cut_checks += 1
                        old_slope = AH472._slope(edge_set, tree, set(u_side) | set(w_side))
                        new_slope = AH472._slope(edge_set, new_tree, set(u_side))
                        observed = old_slope - new_slope
                        if predicted != observed:
                            raise AssertionError(
                                f"Raw-boundary identity mismatch e={retained}, f={removed}, "
                                f"g={inserted}: predicted={predicted}, observed={observed}, "
                                f"raw_WB={raw_wb}, raw_UW={raw_uw}"
                            )
                        profile[(raw_wb, raw_uw)] += 1
                        delta_histogram[observed] += 1
                        signs["positive" if predicted > 0 else
                              "negative" if predicted < 0 else "zero"] += 1
                        witnesses += 1
                        max_wb, max_uw = max(max_wb, raw_wb), max(max_uw, raw_uw)

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "spanning_trees": len(records),
        "witnesses": witnesses,
        "raw_boundary_identity": "Delta m = |E(W,B)| - |E(U,W)|; equivalently, the common-chord terms are (|E(W,B)|-1) - (|E(U,W)|-1), because g is the unique old-tree exchange chord across W|B and f is the unique new chord across U|W.",
        "distinct_raw_boundary_profiles": len(profile),
        "raw_boundary_profiles": [
            {"edges_WB": p, "edges_UW": q, "count": n}
            for (p, q), n in sorted(profile.items())
        ],
        "sign_counts": dict(signs),
        "delta_histogram": {str(k): delta_histogram[k] for k in sorted(delta_histogram)},
        "maximum_edges_WB": max_wb,
        "maximum_edges_UW": max_uw,
        "tree_boundary_configuration_checks": tree_crossing_checks,
        "fundamental_cut_crossing_checks": fundamental_cut_checks,
        "all_witnesses_match_raw_boundary_identity": witnesses == 828696 and fundamental_cut_checks == witnesses,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "interpretation_limit": "Exact edge-boundary identity for the auxiliary graph and the specified spanning-tree exchange; not a knot/link invariant and not a probabilistic claim."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
