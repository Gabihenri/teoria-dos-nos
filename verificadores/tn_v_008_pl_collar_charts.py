#!/usr/bin/env python3
"""AH.7.832: exact PL collar charts for the TN-V-008 SVG tangle disks.

The two simple, star-shaped polygonal collars have the six SVG endpoints
as marked boundary vertices. Exact fan triangulations map both collars to
one common 18-gon. This does not interpolate strands or prove ambient
isotopy.
"""
from fractions import Fraction as Q
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "diagramas" / "reidemeister-III.svg"
LABELS = ("A", "B", "C")
MARKED_INDEX = {
    "R_B": 0, "R_A": 4, "R_C": 7,
    "L_B": 11, "L_A": 12, "L_C": 13,
}
POLYGONS = {
    "before": (
        (560,430),(650,450),(680,350),(650,260),(600,275),
        (650,180),(650,120),(600,165),(500,80),(200,80),
        (70,100),(120,190),(120,250),(120,430),(70,500),
        (200,600),(500,600),(520,500),
    ),
    "after": (
        (1400,470),(1500,500),(1520,400),(1500,350),(1400,370),
        (1500,250),(1500,120),(1400,155),(1300,80),(1000,80),
        (870,100),(920,190),(920,370),(920,430),(870,520),
        (1000,620),(1300,620),(1360,540),
    ),
}
MODEL = (
    (100,0),(94,-34),(77,-64),(50,-87),(17,-98),(-17,-98),
    (-50,-87),(-77,-64),(-94,-34),(-100,0),(-94,34),(-77,64),
    (-50,87),(-17,98),(17,98),(50,87),(77,64),(94,34),
)


def cross(a, b, c):
    return ((b[0]-a[0])*(c[1]-b[1])
            - (b[1]-a[1])*(c[0]-b[0]))


def det_from(o, a, b):
    return ((a[0]-o[0])*(b[1]-o[1])
            - (a[1]-o[1])*(b[0]-o[0]))


def on_segment(a, b, p):
    return (cross(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def segments_intersect(a, b, c, d):
    o1, o2 = cross(a, b, c), cross(a, b, d)
    o3, o4 = cross(c, d, a), cross(c, d, b)
    if o1 == 0 and on_segment(a, b, c): return True
    if o2 == 0 and on_segment(a, b, d): return True
    if o3 == 0 and on_segment(c, d, a): return True
    if o4 == 0 and on_segment(c, d, b): return True
    return ((o1 > 0) != (o2 > 0) and (o3 > 0) != (o4 > 0))


def simple_polygon(poly, label):
    n = len(poly)
    for i in range(n):
        for j in range(i+1, n):
            if j == i+1 or (i == 0 and j == n-1):
                continue
            assert not segments_intersect(
                poly[i], poly[(i+1)%n], poly[j], poly[(j+1)%n]
            ), (label, "self-intersection", i, j)


def inside_or_boundary(point, poly):
    # Exact ray casting; boundary points are accepted separately.
    for i in range(len(poly)):
        if on_segment(poly[i], poly[(i+1)%len(poly)], point):
            return True
    x, y = point
    inside = False
    for i, (x1, y1) in enumerate(poly):
        x2, y2 = poly[(i+1)%len(poly)]
        if (y1 > y) != (y2 > y):
            x_cross = x1 + (y-y1)*(x2-x1)/(y2-y1)
            if x < x_cross:
                inside = not inside
    return inside


def strictly_inside(point, poly):
    return (inside_or_boundary(point, poly)
            and not any(on_segment(poly[i], poly[(i+1)%len(poly)], point)
                        for i in range(len(poly))))


def centroid(poly):
    n = Q(len(poly))
    return (sum(p[0] for p in poly)/n,
            sum(p[1] for p in poly)/n)


def parse_path(root, element_id):
    node = root.find(f".//*[@id='{element_id}']")
    assert node is not None, f"missing SVG path {element_id}"
    tokens = re.findall(r"[ML]|-?\d+(?:\.\d+)?", node.attrib["d"])
    points, i = [], 0
    while i < len(tokens):
        assert tokens[i] in ("M", "L"), (element_id, tokens[i])
        points.append((Q(tokens[i+1]), Q(tokens[i+2])))
        i += 3
    assert len(points) >= 2, element_id
    return tuple(points)


def check_fan(poly, center, label):
    determinants = [
        det_from(center, poly[i], poly[(i+1)%len(poly)])
        for i in range(len(poly))
    ]
    assert all(d < 0 for d in determinants), (label, determinants)
    assert strictly_inside(center, poly), (label, "fan center not interior")
    return determinants


def check_path_stays_in_collar(path, poly, label):
    for i, point in enumerate(path):
        assert inside_or_boundary(point, poly), (label, "outside", point)
        if i not in (0, len(path)-1):
            assert strictly_inside(point, poly), (
                label, "interior path vertex on collar boundary", point
            )
    # Every segment must avoid the collar boundary except at its designated
    # first/last endpoint. Collinear overlap with the boundary is rejected.
    for i, (p, q) in enumerate(zip(path, path[1:])):
        for j, (a, b) in enumerate(zip(poly, poly[1:]+poly[:1])):
            if not segments_intersect(p, q, a, b):
                continue
            shared = {p, q}.intersection({a, b})
            collinear = cross(p, q, a) == 0 and cross(p, q, b) == 0
            assert len(shared) == 1 and not collinear, (
                label, "unexpected boundary intersection", i, j
            )
            allowed = ((i == 0 and p == path[0])
                       or (i == len(path)-2 and q == path[-1]))
            assert allowed, (label, "boundary hit away from endpoint", i, j)


def main():
    root = ET.parse(SVG).getroot()
    model = tuple((Q(x), Q(y)) for x, y in MODEL)
    model_center = (Q(0), Q(0))
    model_dets = check_fan(model, model_center, "model")
    assert len(model) == 18

    centers = {
        "before": (Q(560), Q(290)),
        "after": (Q(1380), Q(375)),
    }
    for panel, raw in POLYGONS.items():
        poly = tuple((Q(x), Q(y)) for x, y in raw)
        simple_polygon(poly, panel)
        center = centers[panel]
        source_dets = check_fan(poly, center, panel)
        paths = {name: parse_path(root, f"riii-{panel}-{name}")
                 for name in LABELS}

        for name, path in paths.items():
            assert path[0] == poly[MARKED_INDEX[f"L_{name}"]], (
                panel, name, "left endpoint mismatch", path[0]
            )
            assert path[-1] == poly[MARKED_INDEX[f"R_{name}"]], (
                panel, name, "right endpoint mismatch", path[-1]
            )
            check_path_stays_in_collar(path, poly, f"{panel}-{name}")

        ratios = [model_dets[i] / source_dets[i] for i in range(18)]
        assert all(r > 0 for r in ratios)
        print(f"{panel}: simple collar, six exact marked endpoints,")
        print("  and all strand segments contained with no extra")
        print("  collar-boundary intersections.")
        print("  Eighteen fan triangles map orientation-preservingly.")
        print("  Exact determinant ratios:", ratios)

    print("AH.7.832 TN-V-008 PL collar charts: PASS")
    print("Both concrete tangle disks map to the same marked model disk.")
    print("Scope: charts and collar containment only; no strand isotopy,")
    print("crossing control through time, or ambient isotopy is certified.")


if __name__ == "__main__":
    main()
