#!/usr/bin/env python3
"""Barycentric semisimplicial model of the compact Borromean core.

Flags in the local face posets of the eight truncated tetrahedra are
identified across paired hexagons. Distinct simplex occurrences are retained
when their global vertex sets coincide: the result is semisimplicial, not an
abstract simplicial complex.

Checks: face identities, boundary squared zero, Euler characteristic,
boundary subdivision counts, duplicate vertex sets, and homology dimensions
over selected finite fields. Integral homology and cup/Massey products are
not computed.
"""
from collections import Counter, defaultdict
from itertools import combinations
import re

FACES = ("012", "013", "023", "123")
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
    if not match or len(set(match.group(2))) != 3:
        raise ValueError(f"Invalid face pairing: {entry}")
    return int(match.group(1)), match.group(2)


def complete_face_map(face, image):
    mapping = {int(a): int(b) for a, b in zip(face, image)}
    mapping[next(v for v in range(4) if str(v) not in face)] = next(
        v for v in range(4) if str(v) not in image
    )
    return mapping


class DSU:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def build_local_face_posets():
    cells, immediate, closure = {}, {}, {}
    for tet in range(8):
        vertices = [
            (tet, "v", u, v)
            for u in range(4) for v in range(4) if u != v
        ]
        short_edges = [
            (tet, "s", u, *sorted((v, w)))
            for u in range(4)
            for v, w in combinations([x for x in range(4) if x != u], 2)
        ]
        long_edges = [
            (tet, "l", u, v) for u, v in combinations(range(4), 2)
        ]
        triangles = [(tet, "T", u) for u in range(4)]
        hexagons = [(tet, "H", face) for face in FACES]
        polyhedron = (tet, "P")
        cells[tet] = {
            0: vertices,
            1: short_edges + long_edges,
            2: triangles + hexagons,
            3: [polyhedron],
        }
        for edge in short_edges:
            _, _, u, v, w = edge
            immediate[edge] = [(tet, "v", u, v), (tet, "v", u, w)]
        for edge in long_edges:
            _, _, u, v = edge
            immediate[edge] = [(tet, "v", u, v), (tet, "v", v, u)]
        for face in triangles:
            _, _, u = face
            immediate[face] = [edge for edge in short_edges if edge[2] == u]
        for face in hexagons:
            _, _, label = face
            fv = list(map(int, label))
            edges = [
                (tet, "s", u, *sorted(x for x in fv if x != u))
                for u in fv
            ]
            edges.extend(
                (tet, "l", u, v) for u, v in combinations(fv, 2)
            )
            immediate[face] = edges
        immediate[polyhedron] = triangles + hexagons

    for tet in range(8):
        for dimension in range(1, 4):
            for cell in cells[tet][dimension]:
                seen, stack = set(), list(immediate[cell])
                while stack:
                    lower_cell = stack.pop()
                    if lower_cell not in seen:
                        seen.add(lower_cell)
                        stack.extend(immediate.get(lower_cell, []))
                closure[cell] = seen
    return cells, closure


def all_local_flags(cells, closure):
    flags = []
    for tet in range(8):
        for length in range(1, 5):
            for dimensions in combinations(range(4), length):
                def extend(chain, position):
                    if position == len(dimensions):
                        flags.append(tuple(chain))
                        return
                    dimension = dimensions[position]
                    if position == 0:
                        candidates = cells[tet][dimension]
                    else:
                        candidates = [
                            cell for cell in cells[tet][dimension]
                            if chain[-1] in closure.get(cell, set())
                        ]
                    for cell in candidates:
                        extend(chain + [cell], position + 1)
                extend([], 0)
    return flags


def contained_in_hexagon(cell, tet, face):
    if cell[0] != tet:
        return False
    kind = cell[1]
    face_vertices = set(map(int, face))
    if kind == "v":
        return cell[2] in face_vertices and cell[3] in face_vertices
    if kind == "s":
        return (
            cell[2] in face_vertices
            and cell[3] in face_vertices
            and cell[4] in face_vertices
        )
    if kind == "l":
        return cell[2] in face_vertices and cell[3] in face_vertices
    if kind == "H":
        return cell[2] == face
    return False


def transport_cell(cell, target_tet, source_face, mapping):
    kind = cell[1]
    if kind == "v":
        return (target_tet, "v", mapping[cell[2]], mapping[cell[3]])
    if kind == "s":
        return (
            target_tet, "s", mapping[cell[2]],
            *sorted((mapping[cell[3]], mapping[cell[4]]))
        )
    if kind == "l":
        return (
            target_tet, "l",
            *sorted((mapping[cell[2]], mapping[cell[3]]))
        )
    if kind == "H":
        target_face = "".join(
            sorted(str(mapping[int(v)]) for v in source_face)
        )
        return (target_tet, "H", target_face)
    raise ValueError(f"Cell cannot lie in a paired hexagon: {cell}")


def quotient_flags(flags):
    index = {flag: i for i, flag in enumerate(flags)}
    dsu = DSU(range(len(flags)))
    pairings, maps = {}, {}
    for tet, row in enumerate(ROWS):
        for face, raw in zip(FACES, row):
            target, image = parse(raw)
            pairings[(tet, face)] = (target, image)
            maps[(tet, face)] = complete_face_map(face, image)

    for (tet, face), (target, image) in pairings.items():
        target_face = "".join(sorted(image))
        back_target, back_image = pairings[(target, target_face)]
        assert back_target == tet
        reverse = complete_face_map(target_face, back_image)
        forward = maps[(tet, face)]
        assert all(reverse[forward[v]] == v for v in range(4))

    paired_faces = 0
    for (tet, face), (target, image) in pairings.items():
        target_face = "".join(sorted(image))
        if (tet, face) > (target, target_face):
            continue
        paired_faces += 1
        mapping = maps[(tet, face)]
        for flag in flags:
            if all(contained_in_hexagon(cell, tet, face) for cell in flag):
                image_flag = tuple(
                    transport_cell(cell, target, face, mapping)
                    for cell in flag
                )
                assert image_flag in index, (flag, image_flag)
                dsu.union(index[flag], index[image_flag])
    assert paired_faces == 16

    groups = defaultdict(list)
    for i, flag in enumerate(flags):
        groups[dsu.find(i)].append(flag)
    root_of = {
        flag: root for root, group in groups.items() for flag in group
    }
    return groups, root_of


def boundary_matrices(groups, root_of):
    simplices = defaultdict(list)
    for root, group in groups.items():
        simplices[len(group[0]) - 1].append(root)
    boundaries = {}
    for dimension in range(1, 4):
        matrix = {}
        for root in simplices[dimension]:
            representative = groups[root][0]
            coefficients = defaultdict(int)
            for i in range(dimension + 1):
                face = representative[:i] + representative[i + 1:]
                coefficients[root_of[face]] += (-1) ** i
            matrix[root] = {
                face: coefficient
                for face, coefficient in coefficients.items()
                if coefficient
            }
        boundaries[dimension] = matrix
    return simplices, boundaries


def check_face_identities(groups, root_of):
    for group in groups.values():
        simplex = group[0]
        dimension = len(simplex) - 1
        if dimension < 2:
            continue
        for i in range(dimension + 1):
            for j in range(i + 1, dimension + 1):
                after_j = simplex[:j] + simplex[j + 1:]
                left = after_j[:i] + after_j[i + 1:]
                after_i = simplex[:i] + simplex[i + 1:]
                right = after_i[:j - 1] + after_i[j:]
                assert root_of[left] == root_of[right]


def check_boundary_squared(boundaries):
    for dimension in (2, 3):
        for simplex, boundary in boundaries[dimension].items():
            composite = defaultdict(int)
            for face, coefficient in boundary.items():
                for subface, second_coefficient in boundaries[dimension - 1][face].items():
                    composite[subface] += coefficient * second_coefficient
            assert all(value == 0 for value in composite.values()), (
                dimension, simplex, dict(composite)
            )


def modular_rank(columns, prime):
    pivots = {}
    for column in columns:
        vector = {
            row: coefficient % prime
            for row, coefficient in column.items()
            if coefficient % prime
        }
        while vector:
            pivot = max(vector)
            if pivot not in pivots:
                inverse = pow(vector[pivot], -1, prime)
                pivots[pivot] = {
                    row: (value * inverse) % prime
                    for row, value in vector.items()
                    if (value * inverse) % prime
                }
                break
            factor = vector[pivot]
            for row, value in pivots[pivot].items():
                updated = (vector.get(row, 0) - factor * value) % prime
                if updated:
                    vector[row] = updated
                elif row in vector:
                    del vector[row]
    return len(pivots)


def ranks_and_betti(simplices, boundaries, prime):
    indices = {
        dimension: {root: i for i, root in enumerate(simplices[dimension])}
        for dimension in range(4)
    }
    ranks = {}
    for dimension in range(1, 4):
        columns = []
        for simplex, boundary in boundaries[dimension].items():
            columns.append({
                indices[dimension - 1][face]: coefficient
                for face, coefficient in boundary.items()
            })
        ranks[dimension] = modular_rank(columns, prime)
    betti = {
        dimension: (
            len(simplices[dimension])
            - ranks.get(dimension, 0)
            - ranks.get(dimension + 1, 0)
        )
        for dimension in range(4)
    }
    return ranks, betti


def boundary_subcomplex_counts(groups):
    boundary_roots = set()
    for root, group in groups.items():
        flag = group[0]
        tet = flag[0][0]
        for u in range(4):
            def lies_in_triangle(cell):
                if cell[0] != tet:
                    return False
                if cell[1] == "v":
                    return cell[2] == u
                if cell[1] == "s":
                    return cell[2] == u
                if cell[1] == "T":
                    return cell[2] == u
                return False
            if all(lies_in_triangle(cell) for cell in flag):
                boundary_roots.add(root)
                break
    return Counter(
        len(groups[root][0]) - 1 for root in boundary_roots
    )


def duplicate_vertex_set_counts(groups, root_of):
    cell_orbit = {
        flag[0]: root_of[flag]
        for flag in root_of if len(flag) == 1
    }
    by_vertices = defaultdict(list)
    for root, group in groups.items():
        simplex = group[0]
        dimension = len(simplex) - 1
        vertex_tuple = tuple(cell_orbit[cell] for cell in simplex)
        by_vertices[(dimension, vertex_tuple)].append(root)
    duplicates = Counter()
    for (dimension, _), roots in by_vertices.items():
        if len(roots) > 1:
            duplicates[dimension] += len(roots) - 1
    return duplicates


def main():
    cells, closure = build_local_face_posets()
    local_cell_counts = tuple(
        sum(len(cells[t][dimension]) for t in range(8))
        for dimension in range(4)
    )
    assert local_cell_counts == (96, 144, 64, 8)

    flags = all_local_flags(cells, closure)
    local_flag_counts = Counter(len(flag) - 1 for flag in flags)
    assert len(flags) == 3496
    assert local_flag_counts == Counter({0: 312, 1: 1168, 2: 1440, 3: 576})

    groups, root_of = quotient_flags(flags)
    simplices, boundaries = boundary_matrices(groups, root_of)
    counts = {dimension: len(simplices[dimension]) for dimension in range(4)}
    assert counts == {0: 128, 1: 800, 2: 1248, 3: 576}

    check_face_identities(groups, root_of)
    check_boundary_squared(boundaries)

    euler = sum((-1) ** dimension * counts[dimension] for dimension in range(4))
    assert euler == 0

    boundary_counts = boundary_subcomplex_counts(groups)
    assert boundary_counts == Counter({0: 96, 1: 288, 2: 192})

    duplicates = duplicate_vertex_set_counts(groups, root_of)
    assert duplicates == Counter({1: 48, 2: 76, 3: 32})

    field_results = {}
    for prime in (2, 3, 1000003):
        ranks, betti = ranks_and_betti(simplices, boundaries, prime)
        assert ranks == {1: 127, 2: 670, 3: 576}
        assert betti == {0: 1, 1: 3, 2: 2, 3: 0}
        field_results[prime] = (ranks, betti)

    print("Local truncated-polyhedron cells (0,1,2,3):", local_cell_counts)
    print("Local barycentric flags by dimension:", dict(sorted(local_flag_counts.items())))
    print("Paired hexagonal faces:", 16)
    print("Quotient semisimplicial simplices (0,1,2,3):", counts)
    print("Face identities: PASS")
    print("Boundary squared equals zero: PASS")
    print("Compact-core Euler characteristic:", euler)
    print("Boundary semisimplicial counts (0,1,2):", dict(sorted(boundary_counts.items())))
    print("Duplicate vertex-set simplices by dimension:", dict(sorted(duplicates.items())))
    print("Homology dimensions over F_2, F_3, F_1000003:")
    for prime, (ranks, betti) in field_results.items():
        print(f"  F_{prime}: ranks={ranks}, Betti={betti}")
    print("Integral homology, torsion, Alexander-Whitney products, and Massey products: NOT COMPUTED")


if __name__ == "__main__":
    main()
