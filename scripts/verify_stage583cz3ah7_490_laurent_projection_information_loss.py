#!/usr/bin/env python3
"""AH.7.490: quantify information loss in the Laurent projection X,Y -> X-Y."""
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7489", HERE / "verify_stage583cz3ah7_489_bivariate_boundary_generating_function.py"
)
AH489 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH489)
AH488 = AH489.AH488
AH472 = AH489.AH472
AH456 = AH489.AH456


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    joint = defaultdict(Counter)
    projected = defaultdict(Counter)
    total = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                u_side, w_side, b_side = AH488.partition_for(
                    vertices, tree, retained, removed
                )
                for inserted in sorted(edge_set - tree):
                    if not (((inserted[0] in w_side and inserted[1] in b_side)
                             or (inserted[1] in w_side and inserted[0] in b_side))):
                        continue
                    cut = AH472._components(vertices, tree, {removed})
                    if not any(AH472._crosses(inserted, side) for side in cut):
                        continue
                    x = AH488.between_count(edge_set, w_side, b_side)
                    y = AH488.between_count(edge_set, u_side, w_side)
                    sig = (
                        len(set(retained) & set(removed)),
                        len(set(retained) & set(inserted)),
                        len(set(removed) & set(inserted)),
                        len(set(retained) | set(removed) | set(inserted)),
                    )
                    joint[sig][(x, y)] += 1
                    projected[sig][x - y] += 1
                    total += 1

    pair_support = sum(len(h) for h in joint.values())
    difference_support = sum(len(h) for h in projected.values())
    collision_excess = pair_support - difference_support
    collision_fibers = 0
    max_fiber_size = 0
    examples = []
    for sig, hist in joint.items():
        fibers = defaultdict(set)
        for x, y in hist:
            fibers[x-y].add((x, y))
        for delta, pairs in fibers.items():
            max_fiber_size = max(max_fiber_size, len(pairs))
            if len(pairs) > 1:
                collision_fibers += 1
                if len(examples) < 12:
                    examples.append({
                        "class": list(sig),
                        "difference": delta,
                        "distinct_pairs": [list(pair) for pair in sorted(pairs)]
                    })

    if total != 828696 or len(joint) != 8:
        raise AssertionError("Unexpected valid-exchange census")
    if pair_support != 348:
        raise AssertionError(f"Expected 348 joint support pairs, got {pair_support}")
    if collision_excess <= 0 or collision_fibers <= 0:
        raise AssertionError("Projection unexpectedly retained all bivariate support")
    return {
        "valid_directed_exchanges": total,
        "incidence_class_count": len(joint),
        "joint_pair_support_summed_over_classes": pair_support,
        "difference_support_summed_over_classes": difference_support,
        "support_collision_excess": collision_excess,
        "difference_fibers_with_multiple_joint_pairs": collision_fibers,
        "maximum_distinct_pairs_in_one_difference_fiber": max_fiber_size,
        "examples_of_information_loss": examples,
        "projection": "F_s(t,t^-1)=sum_d [sum_{X-Y=d} multiplicity(X,Y)] t^d",
        "conclusion": "The Laurent projection preserves the weighted distribution of X-Y but does not determine the full bivariate boundary distribution when a difference fiber contains multiple distinct pairs.",
        "interpretation_limit": "Exact combinatorial projection for finite auxiliary spanning-tree exchanges; not a knot/link invariant or probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
