#!/usr/bin/env python3
"""Exact endpoint and crossing audit for the TN-V-008 RIII polylines.

This checks the published SVG centreline data after bridging only the
intentional white over/under gaps. It does NOT construct a relative
endpoint-fixed isotopy between the two panels.
"""
from fractions import Fraction
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "diagramas" / "reidemeister-III.svg"
NS = "{http://www.w3.org/2000/svg}"


def parse_polyline(root, element_id, x_shift=0):
    node = root.find(f".//*[@id='{element_id}']")
    assert node is not None, f"missing SVG path {element_id}"
    tokens = re.findall(r"[ML]|-?\d+(?:\.\d+)?", node.attrib["d"])
    points = []
    i = 0
    while i < len(tokens):
        command = tokens[i]
        assert command in ("M", "L"), (element_id, command)
        x, y = Fraction(tokens[i + 1]), Fraction(tokens[i + 2])
        points.append((x + x_shift, y))
        i += 3
    assert len(points) >= 2
    return points


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def segment_intersection(p, p2, q, q2):
    r, s = sub(p2, p), sub(q2, q)
    denominator = det(r, s)
    if denominator == 0:
        return None
    qp = sub(q, p)
    t = det(qp, s) / denominator
    u = det(qp, r) / denominator
    if 0 <= t <= 1 and 0 <= u <= 1:
        return (p[0] + t * r[0], p[1] + t * r[1])
    return None


def crossings(poly_a, poly_b):
    return sorted({
        point
        for a, b in zip(poly_a, poly_a[1:])
        for c, d in zip(poly_b, poly_b[1:])
        if (point := segment_intersection(a, b, c, d)) is not None
    })


def matrix_rank(rows):
    matrix = [[Fraction(v) for v in row] for row in rows]
    if not matrix:
        return 0
    m, n = len(matrix), len(matrix[0])
    pivot_row = 0
    for column in range(n):
        pivot = next((r for r in range(pivot_row, m)
                      if matrix[r][column] != 0), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        value = matrix[pivot_row][column]
        matrix[pivot_row] = [x / value for x in matrix[pivot_row]]
        for r in range(m):
            if r != pivot_row and matrix[r][column] != 0:
                factor = matrix[r][column]
                matrix[r] = [
                    x - factor * y
                    for x, y in zip(matrix[r], matrix[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def main():
    root = ET.parse(SVG).getroot()
    before = {
        name: parse_polyline(root, f"riii-before-{name}")
        for name in "ABC"
    }
    # The After panel is 800 units to the right in the SVG canvas.
    # Translate it back before comparing endpoint configurations.
    after = {
        name: parse_polyline(root, f"riii-after-{name}", x_shift=-800)
        for name in "ABC"
    }

    expected = {
        ("before", "A", "B"): (Fraction(230), Fraction(250)),
        ("before", "A", "C"): (Fraction(450), Fraction(250)),
        ("before", "B", "C"): (Fraction(22800, 67), Fraction(20760, 67)),
        ("after", "A", "B"): (Fraction(450), Fraction(370)),
        ("after", "A", "C"): (Fraction(230), Fraction(370)),
        ("after", "B", "C"): (Fraction(22760, 67), Fraction(20780, 67)),
    }
    for state, family in (("before", before), ("after", after)):
        for a, b in (("A", "B"), ("A", "C"), ("B", "C")):
            found = crossings(family[a], family[b])
            target = expected[(state, a, b)]
            assert found == [target], (
                f"{state} {a}-{b}: found {found}, expected exactly {[target]}"
            )

    # Endpoint correspondence by strand, after panel translation.
    endpoint_pairs = []
    for name in "ABC":
        endpoint_pairs.append((before[name][0], after[name][0], name + "-start"))
        endpoint_pairs.append((before[name][-1], after[name][-1], name + "-end"))

    # A single affine map (x,y)->(ax+by+c, dx+ey+f) would solve
    # this 12x6 rational linear system. Its augmented rank is larger.
    coefficients, augmented = [], []
    for (x, y), (X, Y), label in endpoint_pairs:
        coefficients.append([x, y, 1, 0, 0, 0])
        augmented.append([x, y, 1, 0, 0, 0, X])
        coefficients.append([0, 0, 0, x, y, 1])
        augmented.append([0, 0, 0, x, y, 1, Y])
    rank_coeff = matrix_rank(coefficients)
    rank_aug = matrix_rank(augmented)
    assert rank_coeff == 6 and rank_aug == 7, (
        f"expected affine endpoint incompatibility (6,7), got "
        f"({rank_coeff},{rank_aug})"
    )

    left_before = sorted("ABC", key=lambda n: before[n][0][1])
    left_after = sorted("ABC", key=lambda n: after[n][0][1])
    right_before = sorted("ABC", key=lambda n: before[n][-1][1])
    right_after = sorted("ABC", key=lambda n: after[n][-1][1])
    assert left_before == left_after == ["B", "A", "C"]
    assert right_before == right_after == ["C", "A", "B"]

    print("TN-V-008 endpoint/intersection audit: PASS")
    print("Crossings are exact and unique in both panels; no extra pairwise "
          "intersection occurs in the bridged polygonal centreline model.")
    print("Endpoint order is preserved on both boundary sides: left B-A-C; "
          "right C-A-B.")
    print("No single affine map aligns all six corresponding endpoints "
          "(ranks 6 and 7).")
    print("Conclusion: an endpoint-relative PL boundary alignment may be "
          "possible, but no explicit boundary extension or endpoint-fixed "
          "interpolation is certified by this audit.")


if __name__ == "__main__":
    main()
