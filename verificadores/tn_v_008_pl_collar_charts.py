#!/usr/bin/env python3
"""AH.7.832: exact PL collar charts from the SVG tangle disks to one model disk.

Each panel is enclosed by a weakly convex decagon whose six marked vertices
are exactly the six SVG strand endpoints. A fan triangulation from an
interior rational point defines a PL homeomorphism to a common model
decagon. This constructs boundary-compatible charts only; it does not
interpolate the strands or prove an ambient isotopy.
"""
from fractions import Fraction as Q
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "diagramas" / "reidemeister-III.svg"
LABELS = ("A", "B", "C")
# Boundary order: right side bottom-to-top, then left side top-to-bottom.
MARKED_ORDER = ("R_B", "R_A", "R_C", "L_B", "L_A", "L_C")
MARKED_INDEX = {
    "R_B": 0, "R_A": 1, "R_C": 2,
    "L_B": 5, "L_A": 6, "L_C": 7,
}

# Each polygon has ten vertices. The marked SVG endpoints are vertices
# 0,1,2,5,6,7; vertices 3,4,8,9 are auxiliary boundary corners.
PANEL_POLYGONS = {
    "before": (
        (560,430), (600,275), (600,165), (600,100), (140,100),
        (120,190), (120,250), (120,430), (140,500), (600,500),
    ),
    "after": (
        (1400,470), (1400,370), (1400,155), (1400,100), (940,100),
        (920,190), (920,370), (920,430), (940,520), (1400,520),
    ),
}
MODEL_POLYGON = (
    (10,0), (8,-6), (3,-10), (-3,-10), (-8,-6),
    (-10,0), (-8,6), (-3,10), (3,10), (8,6),
)


def cross(a, b, c):
    return ((b[0]-a[0])*(c[1]-b[1])
            - (b[1]-a[1])*(c[0]-b[0]))


def det_from(o, a, b):
    return ((a[0]-o[0])*(b[1]-o[1])
            - (a[1]-o[1])*(b[0]-o[0]))


def centroid(vertices):
    n = Q(len(vertices))
    return (sum(p[0] for p in vertices)/n,
            sum(p[1] for p in vertices)/n)


def parse_path(root, element_id):
    node = root.find(f".//*[@id='{element_id}']")
    assert node is not None, f"missing SVG path {element_id}"
    tokens = re.findall(r"[ML]|-?\d+(?:\.\d+)?", node.attrib["d"])
    points = []
    i = 0
    while i < len(tokens):
        assert tokens[i] in ("M", "L"), (element_id, tokens[i])
        points.append((Q(tokens[i+1]), Q(tokens[i+2])))
        i += 3
    assert len(points) >= 2, element_id
    return tuple(points)


def check_clockwise_weakly_convex(poly, label):
    turns = [cross(poly[i], poly[(i+1)%len(poly)],
                   poly[(i+2)%len(poly)]) for i in range(len(poly))]
    assert all(t <= 0 for t in turns), (label, turns)
    assert any(t < 0 for t in turns), label
    o = centroid(poly)
    fan_dets = [det_from(o, poly[i], poly[(i+1)%len(poly)])
                for i in range(len(poly))]
    assert all(d < 0 for d in fan_dets), (label, fan_dets)
    return o, fan_dets


def inside_clockwise_convex(point, poly):
    return all(cross(poly[i], poly[(i+1)%len(poly)], point) <= 0
               for i in range(len(poly)))


def main():
    root = ET.parse(SVG).getroot()
    model = tuple((Q(x), Q(y)) for x, y in MODEL_POLYGON)
    model_center, model_dets = check_clockwise_weakly_convex(model, "model")

    for panel, raw_poly in PANEL_POLYGONS.items():
        poly = tuple((Q(x), Q(y)) for x, y in raw_poly)
        center, source_dets = check_clockwise_weakly_convex(poly, panel)
        paths = {name: parse_path(root, f"riii-{panel}-{name}")
                 for name in LABELS}

        for name in LABELS:
            path = paths[name]
            assert path[0] == poly[MARKED_INDEX[f"L_{name}"]], (
                panel, name, "left endpoint mismatch", path[0]
            )
            assert path[-1] == poly[MARKED_INDEX[f"R_{name}"]], (
                panel, name, "right endpoint mismatch", path[-1]
            )
            for point in path:
                assert inside_clockwise_convex(point, poly), (
                    panel, name, "strand vertex outside collar polygon", point
                )

        ratios = []
        for i in range(len(poly)):
            j = (i+1) % len(poly)
            ratio = model_dets[i] / source_dets[i]
            assert ratio > 0
            ratios.append(ratio)

        print(f"{panel}: exact marked endpoints and all path vertices lie")
        print("  in the weakly convex collar polygon.")
        print("  Ten fan triangles map orientation-preservingly.")
        print("  Exact determinant ratios:", ratios)

    print("AH.7.832 TN-V-008 realized PL collar charts: PASS")
    print("Both SVG collar disks map to the same marked model decagon.")
    print("Scope: collar charts and boundary marking only; no strand")
    print("interpolation, crossing control, or ambient isotopy is certified.")


if __name__ == "__main__":
    main()
