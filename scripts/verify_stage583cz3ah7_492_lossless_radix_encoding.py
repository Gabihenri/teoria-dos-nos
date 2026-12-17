#!/usr/bin/env python3
"""AH.7.492: lossless radix encoding of bivariate boundary support."""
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
    edges = set(weights)
    joint = defaultdict(Counter)
    total = 0
    max_x = max_y = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                u_side, w_side, b_side = AH488.partition_for(
                    vertices, tree, retained, removed
                )
                for inserted in sorted(edges - tree):
                    if not (((inserted[0] in w_side and inserted[1] in b_side)
                             or (inserted[1] in w_side and inserted[0] in b_side))):
                        continue
                    cut = AH472._components(vertices, tree, {removed})
                    if not any(AH472._crosses(inserted, side) for side in cut):
                        continue
                    x = AH488.between_count(edges, w_side, b_side)
                    y = AH488.between_count(edges, u_side, w_side)
                    sig = (
                        len(set(retained) & set(removed)),
                        len(set(retained) & set(inserted)),
                        len(set(removed) & set(inserted)),
                        len(set(retained) | set(removed) | set(inserted)),
                    )
                    joint[sig][(x, y)] += 1
                    max_x, max_y = max(max_x, x), max(max_y, y)
                    total += 1

    if total != 828696 or len(joint) != 8:
        raise AssertionError("Unexpected exchange census")
    base = max_x + 1
    if base <= max_x:
        raise AssertionError("Radix does not exceed first-coordinate maximum")

    encoded_support = 0
    total_multiplicity = 0
    max_encoded_exponent = 0
    for sig, histogram in joint.items():
        encoded = Counter()
        for (x, y), multiplicity in histogram.items():
            exponent = x + base * y
            decoded = (exponent % base, exponent // base)
            if decoded != (x, y):
                raise AssertionError(f"Radix decode mismatch: {(x,y)} -> {exponent}")
            encoded[exponent] += multiplicity
            max_encoded_exponent = max(max_encoded_exponent, exponent)
        if len(encoded) != len(histogram):
            raise AssertionError("Distinct bivariate support pairs collided")
        encoded_support += len(encoded)
        total_multiplicity += sum(encoded.values())

    joint_support = sum(len(histogram) for histogram in joint.values())
    if encoded_support != joint_support or total_multiplicity != total:
        raise AssertionError("Encoded support/multiplicity does not match bivariate source")
    return {
        "valid_directed_exchanges": total,
        "incidence_class_count": len(joint),
        "joint_pair_support_summed_over_classes": joint_support,
        "radix_base": base,
        "max_first_coordinate": max_x,
        "max_second_coordinate": max_y,
        "encoded_univariate_support_summed_over_classes": encoded_support,
        "encoded_max_exponent": max_encoded_exponent,
        "all_pairs_decode_exactly": True,
        "no_support_collisions": True,
        "multiplicity_preserved": total_multiplicity == total,
        "coefficient_count_reduction": 0,
        "conclusion": "The radix substitution F(q,q^B) is a lossless univariate encoding on the observed bounded support, but it preserves the number of nonzero support coefficients and is not a guaranteed compression.",
        "interpretation_limit": "Exact encoding of finite auxiliary spanning-tree exchange statistics; not a knot/link invariant or probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
