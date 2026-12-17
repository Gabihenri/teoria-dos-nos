#!/usr/bin/env python3
"""AH.7.475: exact signed decomposition of cut-slope change by two chord classes."""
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


def _crosses_between(edge, left, right):
    a, b = edge
    return (a in left and b in right) or (b in left and a in right)


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    pair_histogram = Counter()
    change_histogram = Counter()
    class_counts = Counter()
    witness_count = 0
    max_left = max_right = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                parts = AH472._components(vertices, tree, {retained, removed})
                endpoints = set(removed)
                fragments = [p for p in parts if p & endpoints]
                opposite = [p for p in parts if p not in fragments]
                if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
                    raise AssertionError("Invalid decomposition into U, W and B")
                b_side = opposite[0]
                old_side = set().union(*fragments)
                old_slope = AH472._slope(edge_set, tree, old_side)

                for w_side, u_side in ((fragments[0], fragments[1]),
                                       (fragments[1], fragments[0])):
                    for inserted in sorted(edge_set - tree):
                        if not _crosses_between(inserted, w_side, b_side):
                            continue
                        new_tree = tree - {removed} | {inserted}
                        new_slope = AH472._slope(edge_set, new_tree, set(u_side))
                        common_chords = edge_set - tree - {inserted}
                        # Positive contribution: common chords W--B.
                        p = sum(_crosses_between(h, w_side, b_side)
                                for h in common_chords)
                        # Negative contribution: common chords U--W.
                        q = sum(_crosses_between(h, u_side, w_side)
                                for h in common_chords)
                        predicted = p - q
                        observed = old_slope - new_slope
                        if predicted != observed:
                            raise AssertionError(
                                f"Signed cut decomposition mismatch e={retained}, "
                                f"f={removed}, g={inserted}: {predicted} != {observed}"
                            )
                        pair_histogram[(p, q)] += 1
                        change_histogram[observed] += 1
                        class_counts["positive" if p > q else
                                     "negative" if p < q else "zero"] += 1
                        witness_count += 1
                        max_left, max_right = max(max_left, p), max(max_right, q)

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "spanning_trees": len(records),
        "witnesses": witness_count,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "signed_decomposition": "Delta m = N(W,B) - N(U,W), where N(X,Y) counts common non-tree edges with one endpoint in X and the other in Y; common chords U-B cancel.",
        "pair_profile_count": len(pair_histogram),
        "pair_profiles": [
            {"positive_chords_WB": p, "negative_chords_UW": q, "count": n}
            for (p, q), n in sorted(pair_histogram.items())
        ],
        "sign_counts": dict(class_counts),
        "change_histogram": {str(k): change_histogram[k]
                             for k in sorted(change_histogram)},
        "maximum_WB_chords": max_left,
        "maximum_UW_chords": max_right,
        "all_witnesses_match_signed_decomposition": True,
        "interpretation_limit": "Exact combinatorial identity for one-edge spanning-tree exchanges in the auxiliary graph; no probabilistic or knot/link invariant claim."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
