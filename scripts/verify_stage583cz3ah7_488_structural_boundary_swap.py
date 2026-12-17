#!/usr/bin/env python3
"""AH.7.488: audit the structural X<->Y boundary swap under exchange reversal."""
import importlib.util
import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7478", HERE / "verify_stage583cz3ah7_478_valid_exchange_stratification.py"
)
AH478 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH478)
AH472 = AH478.AH472
AH456 = AH478.AH456


def between_count(edges, left, right):
    return sum(1 for a, b in edges
               if (a in left and b in right) or (b in left and a in right))


def partition_for(vertices, tree, retained, removed):
    parts = AH472._components(vertices, tree, {retained, removed})
    removed_ends = set(removed)
    fragments = [part for part in parts if part & removed_ends]
    opposite = [part for part in parts if part not in fragments]
    if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
        raise AssertionError("Expected three components U, W, B")
    b_side = opposite[0]
    for w_side, u_side in ((fragments[0], fragments[1]),
                           (fragments[1], fragments[0])):
        if ((retained[0] in u_side and retained[1] in b_side)
                or (retained[1] in u_side and retained[0] in b_side)):
            return u_side, w_side, b_side
    raise AssertionError("Could not orient U,W,B using retained edge")


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edges = set(weights)
    directed = 0
    signature_checks = defaultdict(int)
    self_class_checks = 0
    paired_class_checks = 0
    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        non_tree = edges - tree
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                u_side, w_side, b_side = partition_for(
                    vertices, tree, retained, removed
                )
                # The retained edge must be U-B; the removed tree edge U-W.
                if not (((retained[0] in u_side and retained[1] in b_side)
                         or (retained[1] in u_side and retained[0] in b_side))):
                    raise AssertionError("Retained edge does not join U-B")
                if not (((removed[0] in u_side and removed[1] in w_side)
                         or (removed[1] in u_side and removed[0] in w_side))):
                    raise AssertionError("Removed edge does not join U-W")
                for inserted in sorted(non_tree):
                    if not (((inserted[0] in w_side and inserted[1] in b_side)
                             or (inserted[1] in w_side and inserted[0] in b_side))):
                        continue
                    # Fundamental-cut criterion guarantees T-f+g is a tree.
                    cut = AH472._components(vertices, tree, {removed})
                    if not any(AH472._crosses(inserted, side) for side in cut):
                        continue

                    x = between_count(edges, w_side, b_side)
                    y = between_count(edges, u_side, w_side)

                    # Reverse tree T'=T-f+g. Removing retained e and reverse-removed
                    # g leaves the same three components U,W,B. Reverse orientation:
                    # U'=B, W'=W, B'=U.
                    reverse_tree = (tree - {removed}) | {inserted}
                    reverse_parts = AH472._components(
                        vertices, reverse_tree, {retained, inserted}
                    )
                    if {frozenset(p) for p in reverse_parts} != {
                        frozenset(u_side), frozenset(w_side), frozenset(b_side)
                    }:
                        raise AssertionError("Reverse decomposition changed components")
                    u_rev, w_rev, b_rev = b_side, w_side, u_side
                    if not (((retained[0] in u_rev and retained[1] in b_rev)
                             or (retained[1] in u_rev and retained[0] in b_rev))):
                        raise AssertionError("Reverse retained edge does not join U'-B'")
                    if not (((removed[0] in w_rev and removed[1] in b_rev)
                             or (removed[1] in w_rev and removed[0] in b_rev))):
                        raise AssertionError("Reverse inserted edge does not join W'-B'")
                    xr = between_count(edges, w_rev, b_rev)
                    yr = between_count(edges, u_rev, w_rev)
                    if (xr, yr) != (y, x):
                        raise AssertionError(
                            f"Boundary swap failed: forward {(x,y)}, reverse {(xr,yr)}"
                        )
                    directed += 1
                    sig = (
                        len(set(retained) & set(removed)),
                        len(set(retained) & set(inserted)),
                        len(set(removed) & set(inserted)),
                        len(set(retained) | set(removed) | set(inserted)),
                    )
                    signature_checks[sig] += 1
                    if sig == (sig[1], sig[0], sig[2], sig[3]):
                        self_class_checks += 1
                    else:
                        paired_class_checks += 1

    if directed != 828696:
        raise AssertionError(f"Expected 828696 directed exchanges, got {directed}")
    if len(signature_checks) != 8:
        raise AssertionError(f"Expected eight incidence classes, got {len(signature_checks)}")
    return {
        "valid_directed_exchanges": directed,
        "incidence_class_count": len(signature_checks),
        "structural_boundary_swap_verified": True,
        "reverse_component_partition_preserved": True,
        "self_reversing_class_witnesses": self_class_checks,
        "paired_class_witnesses": paired_class_checks,
        "identity": "X_reverse=Y_forward and Y_reverse=X_forward",
        "all_degrees_consequence": "The structural bijection implies mixed-moment transposition for every pair of nonnegative integer exponents, not only audited finite degrees.",
        "interpretation_limit": "Structural identity for valid spanning-tree exchanges in the auxiliary graph; not a knot/link invariant or probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
