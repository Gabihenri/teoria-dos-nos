#!/usr/bin/env python3
"""AH.7.504: verify S3 covariance of the full three-boundary exchange census."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7494", HERE / "verify_stage583cz3ah7_494_serialization_cost.py"
)
AH494 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH494)
AH488 = AH494.AH488
AH472 = AH488.AH472


def build_three_boundary_histograms():
    vertices, weights, _, _ = AH494.AH456._baseline()
    records = AH494.AH456._precompute_tree_response(vertices, weights)
    edges = set(weights)
    joint = defaultdict(Counter)
    total = 0
    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                u_side, w_side, b_side = AH488.partition_for(
                    vertices, tree, retained, removed
                )
                cut = AH472._components(vertices, tree, {removed})
                for inserted in sorted(edges - tree):
                    if not (((inserted[0] in w_side and inserted[1] in b_side)
                             or (inserted[1] in w_side and inserted[0] in b_side))):
                        continue
                    if not any(AH472._crosses(inserted, side) for side in cut):
                        continue
                    x = AH488.between_count(edges, w_side, b_side)
                    y = AH488.between_count(edges, u_side, w_side)
                    z = AH488.between_count(edges, u_side, b_side)
                    sig = (
                        len(set(retained) & set(removed)),
                        len(set(retained) & set(inserted)),
                        len(set(removed) & set(inserted)),
                        len(set(retained) | set(removed) | set(inserted)),
                    )
                    joint[sig][(x, y, z)] += 1
                    total += 1
    if total != 828696 or len(joint) != 8:
        raise AssertionError("Three-boundary census differs from AH.494")
    return joint, total


def verify():
    joint, total = build_three_boundary_histograms()
    reversal_checks = 0
    rotation_checks = 0
    for sig, hist in joint.items():
        a, b, c, union_size = sig

        # R: (T;e,f,g) -> (T-f+g;e,g,f), an involution.
        reverse_sig = (b, a, c, union_size)
        reverse_hist = Counter({
            (y, x, z): count for (x, y, z), count in hist.items()
        })
        if reverse_hist != joint[reverse_sig]:
            raise AssertionError(f"Reversal S3 covariance failed at {sig}")
        reversal_checks += 1

        # C: (T;e,f,g) -> (T-f+g;g,e,f), an order-three map.
        rotate_sig = (b, c, a, union_size)
        rotate_hist = Counter({
            (z, y, x): count for (x, y, z), count in hist.items()
        })
        if rotate_hist != joint[rotate_sig]:
            raise AssertionError(f"Cyclic S3 covariance failed at {sig}")
        rotation_checks += 1

    totals = {sig: sum(hist.values()) for sig, hist in joint.items()}
    by_weight = defaultdict(list)
    for sig, count in totals.items():
        by_weight[sum(sig[:3])].append(count)
    if any(len(set(values)) != 1 for values in by_weight.values()):
        raise AssertionError("Signature totals are not constant on S3 orbits")
    expected = {0: 50352, 1: 112728, 2: 124248, 3: 67416}
    observed = {k: values[0] for k, values in by_weight.items()}
    if observed != expected:
        raise AssertionError(f"Unexpected totals by weight: {observed}")
    return {
        "valid_directed_exchanges": total,
        "classes": len(joint),
        "three_boundary_support_terms": sum(len(h) for h in joint.values()),
        "reversal_covariance_checks": reversal_checks,
        "cyclic_covariance_checks": rotation_checks,
        "s3_generators": {
            "R": "(T;e,f,g) -> (T-f+g;e,g,f), signature (a,b,c)->(b,a,c), coordinates (x,y,z)->(y,x,z)",
            "C": "(T;e,f,g) -> (T-f+g;g,e,f), signature (a,b,c)->(b,c,a), coordinates (x,y,z)->(z,y,x)"
        },
        "totals_by_hamming_weight": {str(k): observed[k] for k in sorted(observed)},
        "interpretation": "Exact S3 covariance of the full three-boundary histogram in the finite exchange census. The maps are reversible on valid directed exchanges.",
        "scope": "Auxiliary spanning-tree exchange structure; not a knot/link invariant."
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), sort_keys=True))
