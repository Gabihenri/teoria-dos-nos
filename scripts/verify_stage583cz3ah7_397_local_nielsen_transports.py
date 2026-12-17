#!/usr/bin/env python3
"""AH.7.397: explicit Nielsen transports between local spanning-tree bases."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7397_386")
AH392 = _load("verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py", "ah7397_392")
AH381 = AH386.AH381


def _reduce(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def _inverse(word):
    return tuple(-x for x in reversed(word))


def _substitute(word, mapping):
    return _reduce(
        letter
        for symbol in word
        for letter in (mapping[abs(symbol)] if symbol > 0
                       else _inverse(mapping[abs(symbol)]))
    )


def _basis(surface, tree):
    edges = list(surface["edges"])
    generators = [edge for edge in edges if edge not in tree]
    return generators, {edge: index for index, edge in enumerate(generators, 1)}


def _edge_image(edge, sign, target_index):
    index = target_index.get(edge)
    if index is None:
        return ()
    return (index if sign == 1 else -index,)


def _path_image(path, target_index):
    return _reduce(
        letter
        for edge, sign in path
        for letter in _edge_image(edge, sign, target_index)
    )


def _change_map(surface, source_tree, target_tree):
    source_generators, _ = _basis(surface, source_tree)
    _target_generators, target_index = _basis(surface, target_tree)
    root = min(surface["vertices"], key=repr)
    mapping = {}
    for index, edge in enumerate(source_generators, 1):
        u, v = surface["edges"][edge]
        loop = AH392._tree_path(surface, source_tree, root, u)
        loop.append((edge, 1))
        loop.extend((e, -sign) for e, sign in reversed(
            AH392._tree_path(surface, source_tree, root, v)
        ))
        mapping[index] = _path_image(loop, target_index)
    return mapping


def _based_cell_loop(surface, tree, cyclic_edges, start_vertex, connector_tree):
    root = min(surface["vertices"], key=repr)
    _generators, index = _basis(surface, tree)
    # Keep the geometric path from the global local-basepoint fixed while changing bases.
    connector = AH392._tree_path(surface, connector_tree, root, start_vertex)
    walk = list(connector) + list(cyclic_edges)
    walk.extend((edge, -sign) for edge, sign in reversed(connector))
    return _path_image(walk, index)


def _face_walk(face):
    return list(face)


def _boundary_walk(surface, component):
    vertices, edges = component["vertices"], component["edges"]
    if len(vertices) != len(edges):
        raise ValueError("boundary component must have one edge per cyclic vertex")
    walk = []
    for i, edge in enumerate(edges):
        start, end = vertices[i], vertices[(i + 1) % len(vertices)]
        u, v = surface["edges"][edge]
        if (u, v) == (start, end):
            sign = 1
        elif (u, v) == (end, start):
            sign = -1
        else:
            raise ValueError("boundary edge endpoints do not match cyclic vertices")
        walk.append((edge, sign))
    return walk


def _audit_surface(surface, vertex_index):
    tree_a = AH392.spanning_tree(surface, reverse=False)
    tree_b = AH392.spanning_tree(surface, reverse=True)
    if tree_a == tree_b:
        raise AssertionError(f"surface {vertex_index}: local trees coincide")
    generators_a, _ = _basis(surface, tree_a)
    generators_b, _ = _basis(surface, tree_b)
    if len(generators_a) != len(generators_b):
        raise AssertionError("local free graph ranks differ")

    phi = _change_map(surface, tree_a, tree_b)
    psi = _change_map(surface, tree_b, tree_a)
    rank = len(generators_a)
    for generator in range(1, rank + 1):
        if _substitute(phi[generator], psi) != (generator,):
            raise AssertionError(
                f"surface {vertex_index}: B->A after A->B fails on generator {generator}"
            )
        if _substitute(psi[generator], phi) != (generator,):
            raise AssertionError(
                f"surface {vertex_index}: A->B after B->A fails on generator {generator}"
            )

    connector_tree = AH392.spanning_tree(surface, reverse=False)
    face_checks = []
    for face_index, face in enumerate(surface["faces"]):
        start_edge, start_sign = face[0]
        u, v = surface["edges"][start_edge]
        start_vertex = u if start_sign == 1 else v
        word_a = _based_cell_loop(surface, tree_a, _face_walk(face), start_vertex, connector_tree)
        word_b = _based_cell_loop(surface, tree_b, _face_walk(face), start_vertex, connector_tree)
        if _substitute(word_a, phi) != word_b:
            raise AssertionError(
                f"surface {vertex_index}: face {face_index} not transported exactly"
            )
        face_checks.append(face_index)

    boundary_checks = []
    for boundary_index, component in enumerate(surface["boundary_components"]):
        walk = _boundary_walk(surface, component)
        start_vertex = component["vertices"][0]
        word_a = _based_cell_loop(surface, tree_a, walk, start_vertex, connector_tree)
        word_b = _based_cell_loop(surface, tree_b, walk, start_vertex, connector_tree)
        if _substitute(word_a, phi) != word_b:
            raise AssertionError(
                f"surface {vertex_index}: boundary {boundary_index} not transported exactly"
            )
        boundary_checks.append(boundary_index)

    return {
        "vertex": vertex_index,
        "vertices": len(surface["vertices"]),
        "edges": len(surface["edges"]),
        "faces": len(surface["faces"]),
        "tree_a_edges": len(tree_a),
        "tree_b_edges": len(tree_b),
        "free_graph_rank": rank,
        "forward_map_generator_count": len(phi),
        "inverse_map_generator_count": len(psi),
        "forward_map_word_lengths": [len(phi[i]) for i in range(1, rank + 1)],
        "inverse_map_word_lengths": [len(psi[i]) for i in range(1, rank + 1)],
        "both_compositions_are_identity": True,
        "face_boundary_loops_transported": len(face_checks),
        "boundary_inclusions_transported": len(boundary_checks),
        "face_relator_transport_exact": True,
        "boundary_word_transport_exact": True,
        "forward_map": {str(k): list(v) for k, v in phi.items()},
        "inverse_map": {str(k): list(v) for k, v in psi.items()},
    }


def verify():
    surfaces, _gluings = AH386._graph_fixture()
    records = [_audit_surface(surface, i) for i, surface in enumerate(surfaces)]
    if len(records) != 4:
        raise AssertionError("expected four local pair-of-pants surfaces")
    return {
        "vertex_surface_count": len(records),
        "local_free_graph_ranks": [r["free_graph_rank"] for r in records],
        "total_forward_generator_maps": sum(r["forward_map_generator_count"] for r in records),
        "total_inverse_generator_maps": sum(r["inverse_map_generator_count"] for r in records),
        "all_local_compositions_are_identity": all(
            r["both_compositions_are_identity"] for r in records
        ),
        "all_face_boundary_loops_transport_exactly": all(
            r["face_relator_transport_exact"] for r in records
        ),
        "all_boundary_inclusions_transport_exactly": all(
            r["boundary_word_transport_exact"] for r in records
        ),
        "total_face_loops_checked": sum(r["face_boundary_loops_transported"] for r in records),
        "total_boundary_components_checked": sum(r["boundary_inclusions_transported"] for r in records),
        "surfaces": records,
        "interpretation": (
            "For each vertex surface, the two spanning-tree choices define free "
            "bases of the fundamental group of the 1-skeleton. The explicit maps "
            "are obtained by expressing each source fundamental loop in the target "
            "tree basis. Both compositions reduce freely to the identity on every "
            "generator. The based attaching loops of all 2-cells and all boundary "
            "circles are transported exactly. This is an explicit Nielsen change "
            "of basis for the local 1-skeleton free groups, compatible with the "
            "surface attaching and boundary words."
        ),
        "scope": "the four fixed triangulated pair-of-pants complexes in AH.386",
    }


if __name__ == "__main__":
    print(verify())
