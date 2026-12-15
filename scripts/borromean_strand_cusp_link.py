#!/usr/bin/env python3
"""Audit the strand-cusp link from Ibarra–Mathews–Purcell Table 2.2.

Important distinction:
- global ideal 3D edges are unoriented edge classes;
- vertices of a cusp link are END INCIDENCES of those edges at the chosen ideal
  vertex class. If a global edge has both endpoints at the strand cusp, its
  two ends give two link vertices and must not be merged.

The previous version incorrectly used unoriented global-edge classes as link
vertices, obtaining 8 instead of 12 and violating the torus Euler equation.
This version constructs endpoint-incidence classes directly.
"""
import re
from collections import Counter, defaultdict

FACES = ("012", "013", "023", "123")
STRAND_VERTICES = (1, 2, 3)

# Figure 2.3(B) corrects the apparent duplicated label in the last row of
# Table 2.2: tetrahedron 7 is Δ^2_4, not another Δ^1_4.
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
    source = set(map(int, face))
    target = set(map(int, image))
    result = {int(a): int(b) for a, b in zip(face, image)}
    result[next(v for v in range(4) if v not in source)] = \
        next(v for v in range(4) if v not in target)
    return result


def make_union_find(items):
    parent = {item: item for item in items}

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    return parent, find, union


def grouped_classes(items, find):
    groups = defaultdict(list)
    for item in items:
        groups[find(item)].append(item)
    ordered = sorted(groups.values(), key=lambda group: min(group))
    item_to_class = {
        item: class_id
        for class_id, group in enumerate(ordered)
        for item in group
    }
    return ordered, item_to_class


def main():
    entries, maps = {}, {}
    for tetrahedron, row in enumerate(ROWS):
        for face, entry in zip(FACES, row):
            entries[(tetrahedron, face)] = parse(entry)
            maps[(tetrahedron, face)] = full_map(
                face, entries[(tetrahedron, face)][1]
            )

    # First reconstruct unoriented global 3D edge classes. These are not
    # automatically vertices of a cusp link: endpoint incidences matter.
    local_edges = [
        (t, a, b)
        for t in range(8)
        for a in range(4)
        for b in range(a + 1, 4)
    ]
    _, edge_find, edge_union = make_union_find(local_edges)
    for (t, face), (u, _) in entries.items():
        mapping = maps[(t, face)]
        for a in range(4):
            for b in range(a + 1, 4):
                if str(a) in face and str(b) in face:
                    image_edge = tuple(sorted((mapping[a], mapping[b])))
                    edge_union((t, a, b), (u, *image_edge))
    ideal_edge_classes, _ = grouped_classes(local_edges, edge_find)
    assert len(ideal_edge_classes) == 8

    # A cusp-link vertex is an endpoint incidence (t,v,w), where v is the
    # local ideal vertex on the strand cusp and w is the other endpoint.
    corners = [
        (t, v, w)
        for t in range(8)
        for v in STRAND_VERTICES
        for w in range(4)
        if w != v
    ]
    _, corner_find, corner_union = make_union_find(corners)
    for (t, face), (u, _) in entries.items():
        mapping = maps[(t, face)]
        for v in STRAND_VERTICES:
            for w in range(4):
                if v != w and str(v) in face and str(w) in face:
                    v_image, w_image = mapping[v], mapping[w]
                    assert v_image in STRAND_VERTICES
                    corner_union((t, v, w), (u, v_image, w_image))

    link_vertex_classes, corner_class = grouped_classes(corners, corner_find)
    assert len(corners) == 72
    assert len(link_vertex_classes) == 12

    # Every pair (tetrahedron, strand-cusp vertex) gives one link triangle.
    triangles = {
        (t, v): {
            w: corner_class[(t, v, w)]
            for w in range(4) if w != v
        }
        for t in range(8)
        for v in STRAND_VERTICES
    }
    assert len(triangles) == 24
    assert all(len(set(corners.values())) == 3 for corners in triangles.values())

    # Each side of a link triangle is paired by the face opposite w in the
    # original tetrahedron. Verify reciprocity and count side orbits.
    side_pairings = {}
    for (t, v), _ in triangles.items():
        for w in range(4):
            if w == v:
                continue
            face = "".join(str(x) for x in range(4) if x != w)
            u, _image = entries[(t, face)]
            mapping = maps[(t, face)]
            v_image, w_image = mapping[v], mapping[w]
            assert v_image in STRAND_VERTICES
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
    side_orbits = set()
    side_endpoints = {}
    for side, paired_side in side_pairings.items():
        orbit = tuple(sorted((side, paired_side)))
        side_orbits.add(orbit)
        t, v, w = side
        endpoints = sorted(
            corner_class[(t, v, z)]
            for z in range(4) if z not in (v, w)
        )
        side_endpoints[orbit] = endpoints

    assert len(side_orbits) == 36

    # Link 1-skeleton is a multigraph: distinct edges may have the same pair
    # of endpoint classes, so count edge orbits, not unique endpoint pairs.
    valence = Counter()
    adjacency = defaultdict(set)
    for a, b in side_endpoints.values():
        valence[a] += 1
        valence[b] += 1
        adjacency[a].add(b)
        adjacency[b].add(a)

    assert sorted(valence.values()) == [4, 4, 4, 4, 6, 6, 6, 6, 8, 8, 8, 8]
    seen, stack = set(), [0]
    while stack:
        vertex = stack.pop()
        if vertex not in seen:
            seen.add(vertex)
            stack.extend(adjacency[vertex] - seen)
    assert len(seen) == 12

    euler_characteristic = len(link_vertex_classes) - len(side_orbits) + len(triangles)
    assert euler_characteristic == 0

    print("Unoriented global ideal 3D edges:", len(ideal_edge_classes))
    print("Strand-cusp endpoint-incidence classes:", len(link_vertex_classes))
    print("Link triangles:", len(triangles))
    print("Link edge orbits:", len(side_orbits))
    print("All 72 triangle-side incidences paired reciprocally: PASS")
    print("Link 1-skeleton connected: PASS")
    print("Vertex valences:", sorted(valence.values()))
    print("Euler characteristic:", euler_characteristic, "— PASS (torus-compatible)")
    print("Endpoint-incidence classes (local occurrences):")
    for class_id, group in enumerate(link_vertex_classes):
        print(class_id, sorted(group))
    print("Triangle corner classes (t,v):")
    for key in sorted(triangles):
        print(key, triangles[key])


if __name__ == "__main__":
    main()
