#!/usr/bin/env python3
"""AH.7.609-C15: exact lift compatibility filter for torus endpoint germs."""
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS = base["MODELS"]
edges_fn = base["enumerate_cube_edges"]
torus = base["torus_point"]
affine = base["affine"]


def primitive(v):
    den = 1
    for x in v:
        den = lcm(den, x.denominator)
    z = [int(x * den) for x in v]
    g = reduce(gcd, (abs(x) for x in z if x), 0)
    if not g:
        raise ValueError("zero tangent direction")
    w = tuple(x // g for x in z)
    first = next(x for x in w if x)
    return tuple(-x for x in w) if first < 0 else w


def oriented_primitive(v):
    den = 1
    for x in v:
        den = lcm(den, x.denominator)
    z = [int(x * den) for x in v]
    g = reduce(gcd, (abs(x) for x in z if x), 0)
    if not g:
        raise ValueError("zero tangent direction")
    return tuple(x // g for x in z)


def integral_shift(p, q):
    delta = tuple(q[i] - p[i] for i in range(4))
    if any(x.denominator != 1 for x in delta):
        return None
    return tuple(int(x) for x in delta)


def neg(v):
    return tuple(-x for x in v)


def canonical_shift(k):
    nk = neg(k)
    return min(k, nk)


def germs_for(H):
    germs = []
    for edge_id, (p, q) in enumerate(edges_fn(H)):
        d = oriented_primitive(tuple(q[i] - p[i] for i in range(4)))
        # Tangents point from each endpoint into the segment.
        germs.append((edge_id, 0, p, d))
        germs.append((edge_id, 1, q, neg(d)))
    return germs


def pair_signature(g1, g2):
    _, _, p, d = g1
    _, _, q, e = g2
    shift = integral_shift(p, q)
    if shift is None:
        return None, "nonintegral"
    if e == neg(d):
        kind = "compatible-opposite-germs"
    elif e == d:
        kind = "same-side-overlap-candidate"
    elif primitive(d) == primitive(e):
        kind = "collinear-orientation-check"
    else:
        kind = "noncollinear"
    # Keep the two tangent directions ordered only through canonical sorting.
    tangents = tuple(sorted((d, e)))
    return (torus(p), tangents, canonical_shift(shift)), kind


def classify(germs):
    by_vertex = {}
    for g in germs:
        by_vertex.setdefault(torus(g[2]), []).append(g)
    counts = Counter()
    signatures = Counter()
    for items in by_vertex.values():
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                g1, g2 = items[i], items[j]
                if g1[0] == g2[0]:
                    continue
                sig, kind = pair_signature(g1, g2)
                counts[kind] += 1
                if sig is not None:
                    signatures[(kind, sig)] += 1
    return counts, signatures


def affine_signature_counter(germs, H, a):
    out = Counter()
    for i in range(len(germs)):
        for j in range(i + 1, len(germs)):
            g1, g2 = germs[i], germs[j]
            if g1[0] == g2[0] or torus(g1[2]) != torus(g2[2]):
                continue
            p, q = g1[2], g2[2]
            k = integral_shift(p, q)
            if k is None:
                continue
            P, Qp = affine(H, a, p), affine(H, a, q)
            d = tuple(sum(H[r][c] * g1[3][c] for c in range(4)) for r in range(4))
            e = tuple(sum(H[r][c] * g2[3][c] for c in range(4)) for r in range(4))
            kind = "compatible-opposite-germs" if e == neg(d) else (
                "same-side-overlap-candidate" if e == d else (
                    "collinear-orientation-check" if primitive(d) == primitive(e)
                    else "noncollinear"))
            sig = (torus(P), tuple(sorted((d, e))), canonical_shift(
                tuple(sum(H[r][c] * k[c] for c in range(4)) for r in range(4))))
            out[(kind, sig)] += 1
    return out


def main():
    totals = Counter()
    for name, (H, a) in MODELS.items():
        germs = germs_for(H)
        counts, signatures = classify(germs)
        transformed_germs = [
            (edge_id, slot, affine(H, a, p),
             tuple(sum(H[r][c] * d[c] for c in range(4)) for r in range(4)))
            for edge_id, slot, p, d in germs
        ]
        transformed_counts, transformed_signatures = classify(transformed_germs)
        affine_images = affine_signature_counter(germs, H, a)
        assert affine_images == transformed_signatures, (
            name, "affine image does not match direct transformed-germ classification",
            sum((affine_images - transformed_signatures).values()),
            sum((transformed_signatures - affine_images).values()))
        assert transformed_counts == counts, (
            name, "affine map changed germ-pair category counts",
            counts, transformed_counts)
        totals.update(counts)
        print(
            f"{name}: {len(germs)} endpoint germs; "
            f"{sum(counts.values())} distinct-edge germ pairs; "
            f"opposite/compatible={counts['compatible-opposite-germs']}; "
            f"same-side={counts['same-side-overlap-candidate']}; "
            f"collinear-check={counts['collinear-orientation-check']}; "
            f"noncollinear={counts['noncollinear']}."
        )
    print("PASS: all equal-torus endpoint pairs have exact integral deck shifts.")
    print("PASS: direct affine transport agrees with classification of transformed germs and preserves category counts.")
    print("Scope: finite enumerated segments only; compatible local germs do not certify global maximality or a complete torus 1-skeleton.")


if __name__ == "__main__":
    main()
