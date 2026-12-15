#!/usr/bin/env python3
"""Translate the strand-cusp peripheral cycles into the semisimplicial pi_1.

The output is a based word in the deterministic spanning-tree generators of
borromean_semisimplicial_pi1.  This transports the peripheral cycles through
the certified barycentric subdivision map.  It does NOT identify this cusp
with a named Wirtinger meridian m_i.
"""
from collections import defaultdict, deque
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path

import borromean_semisimplicial_core as core
import borromean_strand_cusp_edge_orbits as cusp
import borromean_strand_cusp_subdivision_map as subdivision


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
    with redirect_stdout(StringIO()):
        groups, root_of, strand_roots, edge_map, subdivision_2, U_mu, U_lambda = subdivision.main()

    vertices = sorted(
        (root for root, group in groups.items() if len(group[0]) == 1),
        key=key,
    )
    edges = sorted(
        (root for root, group in groups.items() if len(group[0]) == 2),
        key=key,
    )
    edge_data = {}
    adjacency = defaultdict(list)
    for edge in edges:
        representative = groups[edge][0]
        source = root_of[(representative[0],)]
        target = root_of[(representative[1],)]
        for occurrence in groups[edge]:
            assert root_of[(occurrence[0],)] == source
            assert root_of[(occurrence[1],)] == target
        edge_data[edge] = (source, target)
        adjacency[source].append((target, edge))
        adjacency[target].append((source, edge))

    # Basepoint is a vertex of the selected strand-cusp triangulation.
    triangle = (3, 1)
    labels = cusp.labels(triangle)
    global_vertices = cusp.V[triangle]
    local_label = labels[global_vertices.index(0)]
    basepoint = root_of[((triangle[0], "v", triangle[1], local_label),)]
    assert basepoint in strand_roots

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
    assert set(parent) == set(vertices)

    tree_edges = set(parent_edge.values())
    non_tree = [edge for edge in edges if edge not in tree_edges]
    names = {edge: f"g{i+1}" for i, edge in enumerate(non_tree)}

    def tree_path(vertex):
        steps = []
        current = vertex
        while current != basepoint:
            previous = parent[current]
            edge = parent_edge[current]
            steps.append((edge, previous, current))
            current = previous
        return list(reversed(steps))

    def letter_for(edge, source, target):
        if edge in tree_edges:
            return []
        a, b = edge_data[edge]
        if (source, target) == (a, b):
            return [(names[edge], 1)]
        if (source, target) == (b, a):
            return [(names[edge], -1)]
        raise AssertionError(("oriented edge mismatch", edge, source, target, a, b))

    def based_edge(edge, source, target):
        word = []
        for tree_edge, a, b in tree_path(source):
            word.extend(letter_for(tree_edge, a, b))
        word.extend(letter_for(edge, source, target))
        for tree_edge, a, b in reversed(tree_path(target)):
            word.extend(letter_for(tree_edge, b, a))
        return reduce_word(word)

    def based_path(path):
        word = []
        current = basepoint
        for edge, source, target in path:
            assert current == source, ("peripheral path is not contiguous", current, source)
            word.extend(based_edge(edge, source, target))
            current = target
        assert current == basepoint, ("peripheral path is not closed", current)
        return reduce_word(word)

    # A subdivided old edge [low, high] is [low, barycenter] followed by
    # the reverse of [high, barycenter].  The reverse old orientation reverses
    # this two-edge path, preserving exact endpoint incidence.
    def old_edge_path(edge_name, start, finish):
        low_flag, high_flag = edge_map[edge_name]
        orbit = cusp.orbits[int(edge_name[1:]) - 1]
        low, high = cusp.ends(orbit[0])
        assert (start, finish) in ((low, high), (high, low))
        if (start, finish) == (low, high):
            pieces = [(low_flag, 1), (high_flag, -1)]
        else:
            pieces = [(high_flag, 1), (low_flag, -1)]
        result = []
        for flag_root, direction in pieces:
            representative = groups[flag_root][0]
            a = root_of[(representative[0],)]
            b = root_of[(representative[1],)]
            result.append((flag_root, a, b) if direction == 1 else (flag_root, b, a))
        return result

    def cycle_path(sides, directions):
        path = []
        for side, (start, finish) in zip(sides, directions):
            edge_name = cusp.eid[side]
            path.extend(old_edge_path(edge_name, start, finish))
        return path

    mu_sides = [((3, 1), 3), ((1, 1), 2)]
    mu_directions = [(0, 4), (4, 0)]
    lambda_sides = [((3, 1), 2), ((2, 1), 3), ((2, 2), 3), ((3, 3), 2)]
    lambda_directions = [(0, 1), (1, 5), (5, 3), (3, 0)]

    mu_path = cycle_path(mu_sides, mu_directions)
    lambda_path = cycle_path(lambda_sides, lambda_directions)
    assert len(mu_path) == 4 and len(lambda_path) == 8

    mu_word = based_path(mu_path)
    lambda_word = based_path(lambda_path)

    # The graph presentation's relators are independently reconstructed from
    # every semisimplicial 2-simplex boundary in the companion script.
    payload = {
        "status": "peripheral_cycles_transported_to_based_pi1_words",
        "basepoint": key(basepoint),
        "graph_counts": {
            "vertices": len(vertices),
            "edges": len(edges),
            "tree_edges": len(tree_edges),
            "generators": len(non_tree),
        },
        "basepoint_tree_path_certified": True,
        "peripheral_cycles": {
            "mu_strand": {
                "old_edge_path": [
                    {"edge": cusp.eid[side], "side": repr(side),
                     "from": start, "to": finish}
                    for side, (start, finish) in zip(mu_sides, mu_directions)
                ],
                "subdivided_edge_count": len(mu_path),
                "word": mu_word,
            },
            "lambda_strand": {
                "old_edge_path": [
                    {"edge": cusp.eid[side], "side": repr(side),
                     "from": start, "to": finish}
                    for side, (start, finish) in zip(lambda_sides, lambda_directions)
                ],
                "subdivided_edge_count": len(lambda_path),
                "word": lambda_word,
            },
        },
        "generator_edge_dictionary": [
            {"generator": names[edge], "edge": key(edge),
             "oriented_endpoints": [key(x) for x in edge_data[edge]]}
            for edge in non_tree
        ],
        "marking_status": {
            "peripheral_mu_and_lambda_on_selected_strand_cusp": "TRANSPORTED",
            "identified_with_named_wirtinger_meridian": "NOT_CERTIFIED",
            "strand_cusp_component_index": "NOT_CERTIFIED",
            "reason": "The semisimplicial model and peripheral torus provide a marked cusp subgroup, but no certified ambient path to the diagrammatic Wirtinger basepoint/arcs has yet been fixed."
        },
    }
    output = Path("certificados/borromean_peripheral_pi1_words.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("Cusp basepoint lies in the strand boundary: PASS")
    print("1-skeleton spanning tree connected: PASS")
    print("Peripheral mu path subdivided into 4 edges: PASS")
    print("Peripheral lambda path subdivided into 8 edges: PASS")
    print("Peripheral cycles close at the chosen basepoint: PASS")
    print("mu_strand word length after free reduction:", len(mu_word))
    print("lambda_strand word length after free reduction:", len(lambda_word))
    print("mu_strand word:", mu_word)
    print("lambda_strand word:", lambda_word)
    print("Certificate:", output)
    print("Wirtinger component index: OPEN (not inferred)")


if __name__ == "__main__":
    main()
