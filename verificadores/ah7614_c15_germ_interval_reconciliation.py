#!/usr/bin/env python3
"""AH.7.614-C15: reconcile local germ directions with support interval unions."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7611_c15_component_endpoint_incidence.py"))
quotient = runpy.run_path(str(ROOT / "verificadores/ah7594_c15_support_line_translation_quotient.py"))
MODELS = base["MODELS"]
edges_fn = base["edges_fn"]
direction = base["direction"]
torus = base["torus"]
align = quotient["translation_alignment"]
dot = quotient["dot"]


def sub(p, q):
    return tuple(Q(p[i]) - Q(q[i]) for i in range(4))


def ratio(u, v):
    j = next((i for i, x in enumerate(u) if x), None)
    if j is None:
        return None
    c = v[j] / u[j]
    return c if all(v[i] == c * u[i] for i in range(4)) else None


def interval(p, q, d):
    dd = dot(d, d)
    return tuple(sorted((dot(p, d) / dd, dot(q, d) / dd)))


def main():
    totals = Counter()
    for name, (H, a) in MODELS.items():
        by_vertex = defaultdict(list)
        for edge_id, (p, q) in enumerate(edges_fn(H)):
            d = direction(sub(q, p))
            by_vertex[torus(p)].append((edge_id, 0, p, q, d, sub(q, p)))
            by_vertex[torus(q)].append((edge_id, 1, q, p, d, sub(p, q)))

        counts = Counter()
        for vertex, germs in by_vertex.items():
            for first, second in combinations(germs, 2):
                i, si, x, x_other, d1, u = first
                j, sj, y, y_other, d2, v = second
                c = ratio(u, v)
                if c is None:
                    counts["non-collinear"] += 1
                    continue
                if c > 0:
                    kind = "same-ray"
                else:
                    kind = "opposite-ray"
                counts[kind] += 1
                assert d1 == d2, (name, "collinear germs have inconsistent canonical support direction")
                found = align(x, y, d1)
                assert found is not None, (name, "same quotient vertex lacks translated support alignment")
                z, t = found
                # The aligned endpoint y+z differs from x by an integer multiple
                # of the primitive integer direction; remove that deck shift.
                delta = tuple(Q(y[k]) + z[k] - Q(x[k]) for k in range(4))
                m = ratio(d1, delta)
                assert m is not None and m.denominator == 1, (
                    name, "shared torus endpoint is not an integral deck translate along support",
                    vertex, delta, d1
                )
                z0 = tuple(Q(z[k]) - int(m) * d1[k] for k in range(4))
                assert tuple(Q(y[k]) + z0[k] for k in range(4)) == tuple(Q(x[k]) for k in range(4))
                I = interval(x, x_other, d1)
                J = interval(y, y_other, d1)
                shift = dot(z0, d1) / dot(d1, d1)
                J = (J[0] + shift, J[1] + shift)
                endpoint = dot(x, d1) / dot(d1, d1)
                if kind == "opposite-ray":
                    assert (I[1] == endpoint and J[0] == endpoint) or (
                        J[1] == endpoint and I[0] == endpoint
                    ), (name, "opposite germs do not meet as opposite interval ends", I, J, endpoint)
                    counts["opposite-ray-touch-certified"] += 1
                else:
                    overlap = min(I[1], J[1]) - max(I[0], J[0])
                    assert overlap > 0, (
                        name, "same-ray germs do not have positive interval overlap",
                        I, J, endpoint
                    )
                    counts["same-ray-overlap-certified"] += 1

        totals.update(counts)
        print(f"{name}: {len(by_vertex)} quotient vertices; {sum(counts[k] for k in ('same-ray','opposite-ray','non-collinear'))} germ pairs; {dict(sorted(counts.items()))}.")
    print("PASS: opposite-ray pairs are exact touching ends after deck alignment.")
    print("PASS: same-ray pairs have positive exact interval overlap after deck alignment.")
    print("PASS: non-collinear pairs are kept separate from retilinear continuation.")
    print("Scope: finite enumerated segments and support intervals only; no global maximal-edge or CW-completeness claim.")


if __name__ == "__main__":
    main()
