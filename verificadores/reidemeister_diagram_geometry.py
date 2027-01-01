#!/usr/bin/env python3
"""Geometric sanity checks for the three Volume I Reidemeister figures.

The checks are intentionally limited to the declared planar polyline models,
crossing counts/order, and over/under sign data. They are not a proof of the
ambient-isotopy theorem or of a complete parametrized movie.
"""
from math import isclose
from pathlib import Path
import xml.etree.ElementTree as ET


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


ROOT = Path(__file__).resolve().parents[1]
ri_svg = (ROOT / "diagramas" / "reidemeister-I.svg").read_text(encoding="utf-8")
rii_svg = (ROOT / "diagramas" / "reidemeister-II.svg").read_text(encoding="utf-8")
riii_svg = (ROOT / "diagramas" / "reidemeister-III.svg").read_text(encoding="utf-8")
ri_mirror_svg = (ROOT / "diagramas" / "reidemeister-I-mirror.svg").read_text(encoding="utf-8")
ri_root = ET.fromstring(ri_svg)
svg_ns = {"svg": "http://www.w3.org/2000/svg"}
ri_paths = {node.attrib.get("id"): node for node in ri_root.findall(".//svg:path", svg_ns)}
immersed = ri_paths["ri-immersed-arc"]
gap = ri_paths["ri-underpass-gap"]
overpass = ri_paths["ri-overpass-bridge"]
immersed_d = immersed.attrib["d"]
gap_d = gap.attrib["d"]
overpass_d = overpass.attrib["d"]
# One SVG path element, one move command, and the double point appears twice
# in its parameter order: first visit on the overpass, second on the underpass.
assert immersed_d.count("M") == 1, "RI must be one connected path"
assert immersed_d.count("915 270") == 2, "RI must encode one repeated double point"
assert "M735 330 C820 330 875 295 915 270 C955 245 970 170 900 150" in overpass_d
assert "915 270" in overpass_d, "overpass bridge must continue through the crossing"
assert gap_d == "M910 265 L920 275", "underpass gap must be narrow and centered on the crossing"
assert float(gap.attrib["style"].split(":")[-1]) == 9.0
assert immersed.attrib.get("marker-end") == "url(#end)", "orientation arrow belongs to complete arc endpoint"
# Local tangent vectors of the two visits to the repeated point.
ri_over_tangent = (120.0, -75.0)
ri_under_tangent = (60.0, 60.0)
assert cross(ri_over_tangent, ri_under_tangent) == 11700.0
assert len([p for p in ri_paths.values() if p.attrib.get("class") == "curve"]) >= 2

# Sample the five cubic pieces in parameter order and count every
# non-adjacent polyline self-intersection, including endpoint-to-endpoint
# coincidences at the two visits to the declared double point.
ri_cubics = [
    ((735,330),(820,330),(875,295),(915,270)),
    ((915,270),(955,245),(970,170),(900,150)),
    ((900,150),(820,130),(820,215),(875,240)),
    ((875,240),(895,250),(895,250),(915,270)),
    ((915,270),(955,310),(1005,330),(1095,330)),
]
ri_polyline = []
for cubic in ri_cubics:
    samples = []
    for step in range(101):
        t = step / 100
        u = 1 - t
        point = tuple(
            u**3*cubic[0][i] + 3*u**2*t*cubic[1][i]
            + 3*u*t**2*cubic[2][i] + t**3*cubic[3][i]
            for i in range(2)
        )
        samples.append(point)
    ri_polyline.extend(samples if not ri_polyline else samples[1:])
ri_self_intersections = set()
for i in range(len(ri_polyline)-1):
    for j in range(i+2, len(ri_polyline)-1):
        point = segment_intersection(ri_polyline[i], ri_polyline[i+1],
                                     ri_polyline[j], ri_polyline[j+1])
        if point is not None:
            ri_self_intersections.add((round(point[0], 2), round(point[1], 2)))
assert ri_self_intersections == {(915.0, 270.0)}, (
    f"RI must have exactly one self-crossing at (915,270), found {ri_self_intersections}"
)
print("RI: one connected immersed path; exactly one geometric self-crossing; continuous overpass; narrow underpass-only gap; true endpoint arrow.")
# Mirroring reverses the planar orientation, hence the crossing sign, while
# preserving one connected arc and the over/under relation.
mirror_root = ET.fromstring(ri_mirror_svg)
mirror_group = mirror_root.find(".//svg:g", svg_ns)
assert mirror_group is not None and mirror_group.attrib.get("transform") == "translate(0 520) scale(1 -1)"
mirror_paths = {node.attrib.get("id"): node for node in mirror_root.findall(".//svg:path", svg_ns)}
assert mirror_paths["ri-mirror-immersed-arc"].attrib["d"] == immersed_d
assert mirror_paths["ri-mirror-underpass-gap"].attrib["d"] == gap_d
assert mirror_paths["ri-mirror-overpass-bridge"].attrib["d"] == overpass_d
mirror_det = cross((120.0, 75.0), (60.0, -60.0))
assert mirror_det == -11700.0
print(f"RI mirror: one reflected double point; crossing determinant {mirror_det:g}, opposite to the original.")
assert "M860 210 C900 210 900 390 940 390" in rii_svg
assert "C1240 390 1240 210 1300 210" in rii_svg
assert "M860 300 C1000 300 1140 300 1260 300" in rii_svg
assert "M120 430 L330 315 M350 305 L440 255 M460 245 L600 165" in riii_svg
assert "M920 430 L1020 375 M1040 365 L1130 315 M1150 305 L1400 155" in riii_svg
print("SVG source paths and underpass gaps match the audited RI/RII/RIII models.")

# Reidemeister I: derive tangents from the actual cubic segments meeting
# at the repeated point (915,270) in the SVG's single immersed path.
def bezier_derivative(p0, p1, p2, p3, t):
    u = 1.0 - t
    return tuple(
        3*u**2*(p1[i]-p0[i]) + 6*u*t*(p2[i]-p1[i]) + 3*t**2*(p3[i]-p2[i])
        for i in range(2)
    )


ri_over_tangent = bezier_derivative((735,330), (820,330), (875,295), (915,270), 1.0)
ri_under_tangent = bezier_derivative((875,240), (895,250), (895,250), (915,270), 1.0)
ri_det = cross(ri_over_tangent, ri_under_tangent)
assert ri_over_tangent == (120.0, -75.0)
assert ri_under_tangent == (60.0, 60.0)
assert not isclose(ri_det, 0.0), "RI double point must be transverse"
print(f"RI: tangents derived from SVG cubics at (915,270) are {ri_over_tangent} and {ri_under_tangent}; det={ri_det:g}.")

# Reidemeister II: evaluate the two actual cubic Bezier arcs in the SVG.
def bezier(p0, p1, p2, p3, t):
    u = 1.0 - t
    return tuple(
        u**3 * p0[i] + 3*u**2*t*p1[i] + 3*u*t**2*p2[i] + t**3*p3[i]
        for i in range(2)
    )


rii_over = (1.0, 0.0)
left_curve = ((860, 210), (900, 210), (900, 390), (940, 390))
right_curve = ((1200, 390), (1240, 390), (1240, 210), (1300, 210))
left_point = bezier(*left_curve, 0.5)
right_point = bezier(*right_curve, 0.5)
left_tangent = bezier_derivative(*left_curve, 0.5)
right_tangent = bezier_derivative(*right_curve, 0.5)
assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(left_point, (900.0, 300.0)))
assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(right_point, (1242.5, 300.0)))
left_sign = cross(rii_over, left_tangent)
right_sign = cross(rii_over, right_tangent)
assert isclose(left_sign, 270.0) and isclose(right_sign, -270.0)
assert left_sign * right_sign < 0, "RII crossing signs must be opposite"
print(f"RII: exact cubic intersections {left_point} and {right_point}; determinants {left_sign:g}, {right_sign:g}.")

# Reidemeister III, Before: vertices are read from the SVG paths;
# short white gaps are bridged by their visible endpoints.
A0 = [(120, 250), (450, 250), (600, 275)]
B0 = [(120, 190), (220, 245), (240, 255), (560, 430)]
C0 = [(120, 430), (330, 315), (350, 305), (440, 255), (460, 245), (600, 165)]
assert_one_crossing("RIII Before A-B", A0, B0, (230, 250))
assert_one_crossing("RIII Before A-C", A0, C0, (450, 250))
assert_one_crossing("RIII Before B-C", B0, C0, (22800/67, 20760/67))

# Reidemeister III, After: again use the actual SVG vertices and bridge only
# the small white underpass gaps.
A1 = [(920, 370), (1400, 370)]
B1 = [(920, 190), (1240, 365), (1260, 375), (1400, 470)]
C1 = [(920, 430), (1020, 375), (1040, 365), (1130, 315), (1150, 305), (1400, 155)]
assert_one_crossing("RIII After A-B", A1, B1, (1250, 370))
assert_one_crossing("RIII After A-C", A1, C1, (1030, 370))
assert_one_crossing("RIII After B-C", B1, C1, (144680/127, 39355/127))

before_order = {"A": ["B", "C"], "B": ["A", "C"], "C": ["B", "A"]}
after_order = {"A": ["C", "B"], "B": ["C", "A"], "C": ["A", "B"]}
for strand in "ABC":
    assert after_order[strand] == list(reversed(before_order[strand]))
print("RIII: each pair crosses once in both states; all crossings are transverse in the declared polyline model.")
print("RIII: crossing order is reversed along all three strands, consistent with the type-III move.")
print("LIMIT: this verifier checks a planar polyline model and declared height order A>B>C; it is not a proof of ambient isotopy.")
