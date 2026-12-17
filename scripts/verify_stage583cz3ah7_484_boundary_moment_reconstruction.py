#!/usr/bin/env python3
"""AH.7.484: reconstruct even variation moments from mixed raw-boundary moments."""
import importlib.util
import json
from collections import defaultdict
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7478", HERE / "verify_stage583cz3ah7_478_valid_exchange_stratification.py"
)
AH478 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH478)
AH472 = AH478.AH472
AH456 = AH478.AH456

ORDERS = (2, 4, 6, 8)
EXPECTED = {2: 6371488, 4: 112033888, 6: 2855399008, 8: 92571596128}


def _between_count(edges, left, right):
    return sum(1 for a, b in edges
               if (a in left and b in right) or (b in left and a in right))


def _mixed_key(p, q):
    return f"{p},{q}"


def _reconstruct(mixed, order):
    return sum(
        ((-1) ** q) * comb(order, q) * mixed.get(_mixed_key(order - q, q), 0)
        for q in range(order + 1)
    )


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    edge_set = set(weights)
    mixed_by_class = defaultdict(lambda: defaultdict(int))
    direct_by_class = defaultdict(lambda: defaultdict(int))
    counts = defaultdict(int)
    total = 0

    for record in records:
        tree = {tuple(edge) for edge in record["tree"]}
        for retained in sorted(tree):
            for removed in sorted(tree - {retained}):
                parts = AH472._components(vertices, tree, {retained, removed})
                removed_ends = set(removed)
                fragments = [part for part in parts if part & removed_ends]
                opposite = [part for part in parts if part not in fragments]
                if len(parts) != 3 or len(fragments) != 2 or len(opposite) != 1:
                    raise AssertionError("Expected the three components U, W, B")
                b_side = opposite[0]
                for w_side, u_side in ((fragments[0], fragments[1]),
                                       (fragments[1], fragments[0])):
                    if not ((retained[0] in u_side and retained[1] in b_side)
                            or (retained[1] in u_side and retained[0] in b_side)):
                        continue
                    for inserted in sorted(edge_set - tree):
                        if not ((inserted[0] in w_side and inserted[1] in b_side)
                                or (inserted[1] in w_side and inserted[0] in b_side)):
                            continue
                        # The inserted edge must cross the fundamental cut of T-removed.
                        cut = AH472._components(vertices, tree, {removed})
                        if not any(AH472._crosses(inserted, side) for side in cut):
                            raise AssertionError("Inserted edge fails the fundamental-cut criterion")

                        x = _between_count(edge_set, w_side, b_side)
                        y = _between_count(edge_set, u_side, w_side)
                        delta = x - y
                        signature = (
                            len(set(retained) & set(removed)),
                            len(set(retained) & set(inserted)),
                            len(set(removed) & set(inserted)),
                            len(set(retained) | set(removed) | set(inserted)),
                        )
                        counts[signature] += 1
                        total += 1
                        for order in ORDERS:
                            direct_by_class[signature][str(order)] += delta ** order
                            for q in range(order + 1):
                                p = order - q
                                mixed_by_class[signature][_mixed_key(p, q)] += (x ** p) * (y ** q)

    class_results = {}
    reconstructed_global = {order: 0 for order in ORDERS}
    direct_global = {order: 0 for order in ORDERS}
    for signature in sorted(counts):
        mixed = mixed_by_class[signature]
        reconstructed = {order: _reconstruct(mixed, order) for order in ORDERS}
        direct = {order: direct_by_class[signature][str(order)] for order in ORDERS}
        if reconstructed != direct:
            raise AssertionError(f"Binomial boundary-moment identity failed in class {signature}")
        for order in ORDERS:
            reconstructed_global[order] += reconstructed[order]
            direct_global[order] += direct[order]
        key = ",".join(map(str, signature))
        class_results[key] = {
            "count": counts[signature],
            "mixed_raw_boundary_moments": {
                _mixed_key(p, q): mixed[_mixed_key(p, q)]
                for order in ORDERS for q in range(order + 1)
                for p in [order - q]
            },
            "reconstructed_even_moments": {str(k): reconstructed[k] for k in ORDERS},
            "direct_even_moments": {str(k): direct[k] for k in ORDERS},
            "binomial_identity_verified": True,
        }

    if total != 828696:
        raise AssertionError(f"Expected 828696 valid exchanges, found {total}")
    if reconstructed_global != EXPECTED or direct_global != EXPECTED:
        raise AssertionError("Mixed-boundary reconstruction differs from homologated global moments")

    return {
        "valid_directed_exchanges": total,
        "incidence_class_count": len(class_results),
        "global_even_moments_reconstructed": {str(k): reconstructed_global[k] for k in ORDERS},
        "global_even_moments_direct": {str(k): direct_global[k] for k in ORDERS},
        "all_class_binomial_identities_verified": True,
        "all_class_sums_reproduce_global_moments": True,
        "class_results": class_results,
        "identity": "M_{2k}=sum_{q=0}^{2k}(-1)^q binom(2k,q) sum X^{2k-q}Y^q, where X=|E(W,B)| and Y=|E(U,W)|.",
        "interpretation_limit": "Exact combinatorial moment identities for the finite auxiliary spanning-tree exchange census; not a knot/link invariant or probability distribution."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
