#!/usr/bin/env python3
"""Extract a deterministic based pi_1 presentation from the semisimplicial core.

The output is an unmarked presentation: no generator is identified with a
Wirtinger meridian.  The spanning tree and every 2-simplex boundary are
recorded so the construction can be independently reproduced.
"""
from collections import defaultdict, deque
import json
from pathlib import Path

import borromean_semisimplicial_core as core
import borromean_strand_cusp_edge_orbits as cusp


def key(x):
    return repr(x)


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1][0] == letter[0] and out[-1][1] == -letter[1]:
            out.pop()
        else:
            out.append(letter)
    return out


def main():
    cells, closure = core.build_local_face_posets()
    flags = core.all_local_flags(cells, closure)
    groups, root_of = core.quotient_flags(flags)

    vertices = sorted(
        (root for root, group in groups.items() if len(group[0]) == 1),
        key=key,
    )
    edges = sorted(
        (root for root, group in groups.items() if len(group[0]) == 2),
        key=key,
    )
    faces = sorted(
        (root for root, group in groups.items() if len(group[0]) == 3),
        key=key,
    )
    assert vertices and edges and faces

    edge_data = {}
    adjacency = defaultdict(list)
    for edge in edges:
        representative = groups[edge][0]
        source = root_of[(representative[0],)]
        target = root_of[(representative[1],)]
        # Every occurrence in a quotient edge must have the same ordered ends.
        for occurrence in groups[edge]:
            assert root_of[(occurrence[0],)] == source
            assert root_of[(occurrence[1],)] == target
        edge_data[edge] = (source, target)
        adjacency[source].append((target, edge))
        adjacency[target].append((source, edge))

    # Use the same geometrically marked strand-cusp basepoint as the
    # peripheral-cycle transport script, so both outputs share one tree basis.
    triangle = (3, 1)
    labels = cusp.labels(triangle)
    global_vertices = cusp.V[triangle]
    local_label = labels[global_vertices.index(0)]
    basepoint = root_of[((triangle[0], "v", triangle[1], local_label),)]
    assert basepoint in vertices
    parent = {basepoint: None}
    parent_edge = {}
    queue = deque([basepoint])
    while queue:
        current = queue.popleft()
        for neighbor, edge in sorted(adjacency[current], key=lambda item: (key(item[0]), key(item[1]))):
            if neighbor not in parent:
                parent[neighbor] = current
                parent_edge[neighbor] = edge
                queue.append(neighbor)
    assert set(parent) == set(vertices), (
        "The semisimplicial 1-skeleton is not connected",
        len(parent), len(vertices),
    )

    tree_edges = set(parent_edge.values())
    non_tree_edges = [edge for edge in edges if edge not in tree_edges]
    generator = {edge: f"g{i+1}" for i, edge in enumerate(non_tree_edges)}

    def tree_path(vertex):
        # Return oriented tree edges along basepoint -> vertex.
        steps = []
        current = vertex
        while current != basepoint:
            previous = parent[current]
            edge = parent_edge[current]
            steps.append((edge, previous, current))
            current = previous
        return list(reversed(steps))

    def oriented_edge_letter(edge, source, target):
        if edge in tree_edges:
            return []
        a, b = edge_data[edge]
        if (source, target) == (a, b):
            return [(generator[edge], 1)]
        if (source, target) == (b, a):
            return [(generator[edge], -1)]
        raise AssertionError(("edge endpoints mismatch", edge, source, target, a, b))

    def based_edge_loop(edge, source, target):
        # T_source · edge · reverse(T_target)
        word = []
        for tree_edge, a, b in tree_path(source):
            word.extend(oriented_edge_letter(tree_edge, a, b))
        word.extend(oriented_edge_letter(edge, source, target))
        for tree_edge, a, b in reversed(tree_path(target)):
            word.extend(oriented_edge_letter(tree_edge, b, a))
        return reduce_word(word)

    relators = []
    for face in faces:
        representative = groups[face][0]
        assert len(representative) == 3
        v0, v1, v2 = (root_of[(cell,)] for cell in representative)
        e01 = root_of[(representative[0], representative[1])]
        e02 = root_of[(representative[0], representative[2])]
        e12 = root_of[(representative[1], representative[2])]
        # Boundary orientation: [v0,v1] [v1,v2] [v2,v0].
        word = (
            based_edge_loop(e01, v0, v1)
            + based_edge_loop(e12, v1, v2)
            + based_edge_loop(e02, v2, v0)
        )
        word = reduce_word(word)
        relators.append({"face": key(face), "word": word})

    # Every occurrence of a quotient 2-simplex must have the same ordered
    # vertices, the same three quotient edges, and the same based relator.
    relator_by_face = {row["face"]: row["word"] for row in relators}
    for face in faces:
        representative = groups[face][0]
        rep_edges = (
            root_of[(representative[0], representative[1])],
            root_of[(representative[0], representative[2])],
            root_of[(representative[1], representative[2])],
        )
        for occurrence in groups[face][1:]:
            assert len(occurrence) == 3
            assert all(
                root_of[(representative[i],)] == root_of[(occurrence[i],)]
                for i in range(3)
            )
            occ_edges = (
                root_of[(occurrence[0], occurrence[1])],
                root_of[(occurrence[0], occurrence[2])],
                root_of[(occurrence[1], occurrence[2])],
            )
            assert occ_edges == rep_edges, (face, rep_edges, occ_edges)
            v0, v1, v2 = (root_of[(cell,)] for cell in occurrence)
            e01, e02, e12 = occ_edges
            occurrence_word = reduce_word(
                based_edge_loop(e01, v0, v1)
                + based_edge_loop(e12, v1, v2)
                + based_edge_loop(e02, v2, v0)
            )
            assert occurrence_word == relator_by_face[key(face)], (
                "Face representative changes the based relator",
                face, occurrence_word, relator_by_face[key(face)]
            )

    payload = {
        "status": "computed_unmarked_presentation_with_strand_cusp_basepoint",
        "basepoint": key(basepoint),
        "basepoint_description": "local vertex corner corresponding to global cusp-link vertex 0 in triangle (3,1)",
        "counts": {
            "vertices": len(vertices),
            "edges": len(edges),
            "faces": len(faces),
            "tree_edges": len(tree_edges),
            "generators": len(non_tree_edges),
            "relators": len(relators),
        },
        "spanning_tree": [
            {"edge": key(edge), "parent": key(parent[v]), "child": key(v)}
            for v, edge in sorted(parent_edge.items(), key=lambda item: key(item[0]))
        ],
        "generators": [
            {"name": generator[edge], "edge": key(edge),
             "oriented_endpoints": [key(x) for x in edge_data[edge]]}
            for edge in non_tree_edges
        ],
        "relators": relators,
        "marking_status": {
            "wirtinger_meridian_identification": "NOT_CERTIFIED",
            "strand_cusp_component_index": "NOT_CERTIFIED",
            "reason": "No verified marked path transport from the geometric cusp to the Wirtinger arcs has been supplied."
        },
    }
    output = Path("certificados/borromean_semisimplicial_pi1_presentation.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("Semisimplicial 1-skeleton connected: PASS")
    print("Ordered endpoints consistent on every quotient edge: PASS")
    print("Spanning tree edges:", len(tree_edges))
    print("Non-tree generators:", len(non_tree_edges))
    print("2-simplex relators:", len(relators))
    print("Certificate:", output)
    print("Marked Wirtinger correspondence: OPEN (not inferred)")


if __name__ == "__main__":
    main()
