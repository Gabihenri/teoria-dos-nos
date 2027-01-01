#!/usr/bin/env python3
"""AH.7.831: exact PL map between abstract marked boundary disks for TN-V-008.

The SVG supplies the six labelled tangle ends and their cyclic order.
The fan triangulations below define an explicit orientation-preserving
piecewise-affine homeomorphism between abstract marked disks. This is not
an ambient isotopy of the embedded SVG strands.
"""
from fractions import Fraction
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "diagramas" / "reidemeister-III.svg"
LABELS = ("A", "B", "C")
BOUNDARY_ORDER = ("R_B", "R_A", "R_C", "L_B", "L_A", "L_C")

SOURCE_POLYGON = (
    (3, 0), (2, 2), (-2, 2), (-3, 0), (-2, -2), (2, -2)
)
TARGET_POLYGON = (
    (4, 0), (2, 3), (-2, 3), (-4, 0), (-3, -2), (2, -3)
)


def parse_path_endpoints(root, element_id, x_shift=0):
    node = root.find(f".//*[@id='{element_id}']")
    assert node is not None, f"missing SVG path {element_id}"
    tokens = re.findall(r"[ML]|-?\d+(?:\.\d+)?", node.attrib["d"])
    points = []
    i = 0
    while i < len(tokens):
        assert tokens[i] in ("M", "L"), (element_id, tokens[i])
        x = Fraction(tokens[i + 1]) + x_shift
        y = Fraction(tokens[i + 2])
        points.append((x, y))
        i += 3
    assert len(points) >= 2
    return points[0], points[-1]


def cross(a, b, c):
    return ((b[0] - a[0]) * (c[1] - b[1])
            - (b[1] - a[1]) * (c[0] - b[0]))


def determinant_from_center(v0, v1):
    return v0[0] * v1[1] - v0[1] * v1[0]


def check_endpoint_cyclic_order(root, panel):
    shift = -800 if panel == "after" else 0
    endpoints = {
        name: parse_path_endpoints(root, f"riii-{panel}-{name}", shift)
        for name in LABELS
    }
    left_order = tuple(
        name for name, _ in sorted(
            ((name, endpoints[name][0]) for name in LABELS),
            key=lambda item: item[1][1]
        )
    )
    right_order = tuple(
        name for name, _ in sorted(
            ((name, endpoints[name][1]) for name in LABELS),
            key=lambda item: item[1][1],
            reverse=True
        )
    )
    assert left_order == ("B", "A", "C"), (panel, left_order)
    assert right_order == ("B", "A", "C"), (panel, right_order)
    return endpoints, tuple(
        [f"R_{name}" for name in right_order]
        + [f"L_{name}" for name in left_order]
    )


def check_convex_fan(poly, name):
    center = (Fraction(0), Fraction(0))
    p = tuple((Fraction(x), Fraction(y)) for x, y in poly)
    for i in range(len(p)):
        nxt = p[(i + 1) % len(p)]
        after = p[(i + 2) % len(p)]
        assert cross(p[i], nxt, after) > 0, (
            f"{name} polygon is not strictly convex at vertex {i}"
        )
        assert determinant_from_center(p[i], nxt) > 0, (
            f"{name} fan triangle {i} is not positively oriented"
        )
    return p, center


def main():
    root = ET.parse(SVG).getroot()
    _, before_order = check_endpoint_cyclic_order(root, "before")
    _, after_order = check_endpoint_cyclic_order(root, "after")
    assert before_order == BOUNDARY_ORDER, before_order
    assert after_order == BOUNDARY_ORDER, after_order

    source, source_center = check_convex_fan(SOURCE_POLYGON, "source")
    target, target_center = check_convex_fan(TARGET_POLYGON, "target")
    assert len(source) == len(target) == len(BOUNDARY_ORDER)

    determinants = []
    for i in range(len(source)):
        j = (i + 1) % len(source)
        source_det = determinant_from_center(source[i], source[j])
        target_det = determinant_from_center(target[i], target[j])
        ratio = Fraction(target_det, source_det)
        assert ratio > 0
        determinants.append(ratio)

    # The map is affine on each fan triangle:
    # (0, v_i, v_{i+1}) -> (0, w_i, w_{i+1}).
    # Shared edges agree, all triangles map bijectively, and their
    # cyclic order is preserved; hence the assembled map is a PL disk
    # homeomorphism with the required six marked boundary points.
    print("AH.7.831 TN-V-008 marked-boundary PL correspondence: PASS")
    print("Before and After endpoint cyclic order:",
          ", ".join(BOUNDARY_ORDER))
    print("Six fan triangles map orientation-preservingly.")
    print("Exact affine determinant ratios:", determinants)
    print("Scope: abstract marked disks only; no interpolation of the")
    print("embedded SVG strands and no ambient isotopy are certified.")


if __name__ == "__main__":
    main()
