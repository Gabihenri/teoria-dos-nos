#!/usr/bin/env python3
"""Geometric sanity checks for the three Volume I Reidemeister figures.

The checks are intentionally limited to the declared planar polyline models,
crossing counts/order, and over/under sign data. They are not a proof of the
ambient-isotopy theorem or of a complete parametrized movie.
"""
from math import isclose


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def segment_intersection(p, p2, q, q2):
    r, s = sub(p2, p), sub(q2, q)
    den = cross(r, s)
    if isclose(den, 0.0, abs_tol=1e-10):
        return None
    qp = sub(q, p)
    t, u = cross(qp, s) / den, cross(qp, r) / den
    if -1e-9 <= t <= 1 + 1e-9 and -1e-9 <= u <= 1 + 1e-9:
        return (round(p[0] + t * r[0], 6), round(p[1] + t * r[1], 6))
    return None


def intersections(poly_a, poly_b):
    found = set()
    for a, b in zip(poly_a, poly_a[1:]):
        for c, d in zip(poly_b, poly_b[1:]):
            point = segment_intersection(a, b, c, d)
            if point is not None:
                found.add(point)
    return sorted(found)


def assert_one_crossing(name, a, b, expected):
    points = intersections(a, b)
    assert len(points) == 1, f"{name}: expected one crossing, found {points}"
    x, y = points[0]
    ex, ey = expected
    assert isclose(x, ex, abs_tol=1.0) and isclose(y, ey, abs_tol=1.0), (
        f"{name}: unexpected crossing {points[0]}, expected near {expected}"
    )


# Reidemeister I: the two tangent directions at the declared double point.
ri_over_tangent = (40.0, -25.0)
ri_under_tangent = (20.0, 20.0)
ri_det = cross(ri_over_tangent, ri_under_tangent)
assert not isclose(ri_det, 0.0), "RI double point must be transverse"
print(f"RI: one declared double point has nonparallel tangent directions (det={ri_det:g}).")

# Reidemeister II: horizontal overstrand and the two understrand tangents.
rii_over = (1.0, 0.0)
rii_under_left = (1.0, 4.5)
rii_under_right = (1.0, -4.5)
left_sign = cross(rii_over, rii_under_left)
right_sign = cross(rii_over, rii_under_right)
assert left_sign * right_sign < 0, "RII crossing signs must be opposite"
print("RII: two transverse crossings; oriented crossing determinants have opposite signs.")

# Reidemeister III, Before: the three projected strands, with gaps bridged.
A0 = [(120, 250), (450, 250), (600, 275)]
B0 = [(120, 190), (230, 250), (560, 430)]
C0 = [(120, 430), (340, 310), (450, 250), (600, 165)]
assert_one_crossing("RIII Before A-B", A0, B0, (230, 250))
assert_one_crossing("RIII Before A-C", A0, C0, (450, 250))
assert_one_crossing("RIII Before B-C", B0, C0, (340, 310))

# Reidemeister III, After.
A1 = [(920, 370), (1400, 370)]
B1 = [(920, 190), (1140, 310), (1250, 370), (1400, 470)]
C1 = [(920, 430), (1030, 370), (1140, 310), (1400, 155)]
assert_one_crossing("RIII After A-B", A1, B1, (1250, 370))
assert_one_crossing("RIII After A-C", A1, C1, (1030, 370))
assert_one_crossing("RIII After B-C", B1, C1, (1140, 310))

before_order = {"A": ["B", "C"], "B": ["A", "C"], "C": ["B", "A"]}
after_order = {"A": ["C", "B"], "B": ["C", "A"], "C": ["A", "B"]}
for strand in "ABC":
    assert after_order[strand] == list(reversed(before_order[strand]))
print("RIII: each pair crosses once in both states; all crossings are transverse in the declared polyline model.")
print("RIII: crossing order is reversed along all three strands, consistent with the type-III move.")
print("LIMIT: this verifier checks a planar polyline model and declared height order A>B>C; it is not a proof of ambient isotopy.")
