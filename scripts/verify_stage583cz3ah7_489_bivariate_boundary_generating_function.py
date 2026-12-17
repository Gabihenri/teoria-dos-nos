#!/usr/bin/env python3
"""AH.7.489: audit bivariate boundary generating-polynomial transposition."""
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7488", HERE / "verify_stage583cz3ah7_488_structural_boundary_swap.py"
)
AH488 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH488)
AH472 = AH488.AH472
AH456 = AH488.AH456


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    joint = defaultdict(Counter)
    counts = Counter()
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
                    signature = (
                        len(set(retained) & set(removed)),
                        len(set(retained) & set(inserted)),
                        len(set(removed) & set(inserted)),
                        len(set(retained) | set(removed) | set(inserted)),
                    )
                    joint[signature][(x, y)] += 1
                    counts[signature] += 1
                    total += 1

    self_checks = 0
    pair_checks = 0
    for sig, histogram in joint.items():
        a, b, c, u = sig
        reverse_sig = (b, a, c, u)
        if reverse_sig not in joint:
            raise AssertionError(f"Missing reverse class {reverse_sig}")
        transposed = Counter({(y, x): n for (x, y), n in histogram.items()})
        if transposed != joint[reverse_sig]:
            raise AssertionError(f"Bivariate polynomial mismatch: {sig}")
        if counts[sig] != counts[reverse_sig]:
            raise AssertionError("Reverse class cardinalities differ")
        if sig == reverse_sig:
            self_checks += 1
        else:
            pair_checks += 1

    if total != 828696 or len(joint) != 8:
        raise AssertionError(f"Unexpected census size/classes: {total}/{len(joint)}")
    return {
        "valid_directed_exchanges": total,
        "incidence_class_count": len(joint),
        "distinct_joint_boundary_pairs_summed_over_classes": sum(len(v) for v in joint.values()),
        "self_reversing_classes_checked": self_checks,
        "paired_class_directions_checked": pair_checks,
        "all_bivariate_histograms_transpose_exactly": True,
        "all_reverse_class_sizes_equal": True,
        "generating_identity": "F_reverse(z,w)=F_forward(w,z)",
        "interpretation_limit": "Exact finite bivariate generating polynomials for auxiliary spanning-tree exchanges; not a knot/link invariant or probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
