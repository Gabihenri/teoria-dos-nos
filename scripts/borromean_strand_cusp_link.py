#!/usr/bin/env python3
"""Reconstruct the strand-cusp link from Ibarra–Mathews–Purcell Table 2.2.

The 24 link triangles are indexed by (tetrahedron, local ideal vertex v=1,2,3).
Their corners are recorded by global ideal-edge classes. The script verifies
all 72 directed triangle-side incidences pair reciprocally (36 link edges).

It deliberately does not assign the geometric labels r, r', p, x, y from
Figures 2.1(c) and 2.3(b), nor does it claim to identify peripheral cycles.
"""
import re
from collections import Counter, defaultdict

FACES = ("012", "013", "023", "123")
# Figure 2.3(B) labels each cusp triangle by Δ_i^j. The final row of
# Table 2.2 repeats Δ^1_4 for tetrahedron 7; Figure 2.3(B) shows Δ^2_4.
# Thus (2,4)->7 is a cross-figure correction of an apparent typographical
# duplication, not a literal bijection printed in Table 2.2.
FIGURE_LABEL_TO_TETRAHEDRON = {
    (1, 1): 0, (1, 2): 1, (1, 3): 2, (1, 4): 3,
    (2, 1): 4, (2, 2): 5, (2, 3): 6, (2, 4): 7,
}
assert sorted(FIGURE_LABEL_TO_TETRAHEDRON.values()) == list(range(8))

ROWS = (
    ("3(013)", "1(012)", "1(013)", "5(132)"),
    ("0(013)", "0(023)", "2(021)", "4(132)"),
    ("1(032)", "3(023)", "3(021)", "6(321)"),
    ("2(032)", "0(012)", "2(013)", "7(132)"),
    ("7(013)", "5(012)", "5(013)", "1(132)"),
    ("4(013)", "4(023)", "6(021)", "0(132)"),
    ("5(032)", "7(023)", "7(021)", "2(321)"),
    ("6(032)", "4(012)", "6(013)", "3(132)"),
)

def parse(entry):
    match = re.fullmatch(r"(\d+)\(([0-3]{3})\)", entry)
    if not match:
        raise ValueError(entry)
    return int(match.group(1)), match.group(2)

def full_map(face, image):
    result = {int(a): int(b) for a, b in zip(face, image)}
    result[next(v for v in range(4) if str(v) not in face)] = \
        next(v for v in range(4) if str(v) not in image)
    return result

def main():
    entries, maps = {}, {}
    for tetrahedron, row in enumerate(ROWS):
        for face, entry in zip(FACES, row):
            entries[(tetrahedron, face)] = parse(entry)
            maps[(tetrahedron, face)] = full_map(
                face, entries[(tetrahedron, face)][1]
            )

    parent = {
        (t, a, b): (t, a, b)
        for t in range(8)
        for a in range(4)
        for b in range(a + 1, 4)
    }

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    for (t, face), (u, _) in entries.items():
        mapping = maps[(t, face)]
        for a in range(4):
            for b in range(a + 1, 4):
                if str(a) in face and str(b) in face:
                    image_edge = tuple(sorted((mapping[a], mapping[b])))
                    union((t, a, b), (u, *image_edge))

    classes = defaultdict(list)
    for edge in parent:
        classes[find(edge)].append(edge)

    edge_class = {}
    ordered_classes = sorted(classes.values(), key=lambda group: min(group))
    for class_id, members in enumerate(ordered_classes):
        for edge in members:
            edge_class[edge] = class_id

    triangles = {}
    for t in range(8):
        for v in (1, 2, 3):
            triangles[(t, v)] = {
                w: edge_class[(t, *sorted((v, w)))]
                for w in range(4) if w != v
            }

    assert len(triangles) == 24
    assert len(ordered_classes) == 8

    side_pairings = {}
    for (t, v), _corners in triangles.items():
        for w in _corners:
            face = "".join(str(x) for x in range(4) if x != w)
            u, _image = entries[(t, face)]
            mapping = maps[(t, face)]
            v_image = mapping[v]
            w_image = mapping[w]
            assert v_image in (1, 2, 3)
            side_pairings[(t, v, w)] = (u, v_image, w_image)

    for (t, v, w), (u, v_image, w_image) in side_pairings.items():
        reverse_face = "".join(
            str(x) for x in range(4) if x != w_image
        )
        reverse_t, _ = entries[(u, reverse_face)]
        reverse_map = maps[(u, reverse_face)]
        assert reverse_t == t
        assert reverse_map[v_image] == v
        assert reverse_map[w_image] == w

    assert len(side_pairings) == 72

    link_edges = Counter()
    for corners in triangles.values():
        values = list(corners.values())
        for i in range(3):
            edge = tuple(sorted((values[(i + 1) % 3], values[(i + 2) % 3])))
            link_edges[edge] += 1
    # Each quotient link edge occurs as two triangle-side incidences.
    assert all(multiplicity % 2 == 0 for multiplicity in link_edges.values())
    vertex_valence = Counter()
    for (left, right), multiplicity in link_edges.items():
        edge_multiplicity = multiplicity // 2
        vertex_valence[left] += edge_multiplicity
        vertex_valence[right] += edge_multiplicity
    assert vertex_valence == Counter({0: 6, 1: 6, 2: 16, 3: 8, 4: 16, 5: 8, 6: 6, 7: 6})
    valence_profile = sorted(vertex_valence.values())
    assert valence_profile == [6, 6, 6, 6, 8, 8, 16, 16]

    print("Strand-cusp link triangles: 24 — PASS")
    print("Ideal edge classes: 8 — PASS")
    print("Directed triangle sides: 72; paired link edges: 36")
    print("All side pairings reciprocal: PASS")
    print("Link-vertex graph degrees by edge class:", dict(sorted(vertex_valence.items())))
    print("Link-vertex degree profile:", valence_profile, "— PASS")
    print("Triangle table (t,v): opposite local vertex -> ideal edge class")
    for key in sorted(triangles):
        print(key, triangles[key])
    print("Geometric labels r,r',p,x,y and peripheral cycles: NOT IDENTIFIED")

if __name__ == "__main__":
    main()
