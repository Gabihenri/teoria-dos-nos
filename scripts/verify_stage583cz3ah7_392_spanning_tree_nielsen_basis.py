#!/usr/bin/env python3
"""AH.7.392: explicit Nielsen basis change via primal-dual tree-cotree decompositions."""
import importlib.util
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7392_386")
AH385 = AH386.AH385


class UnionFind:
    def __init__(self, items):
        self.parent = {item: item for item in items}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a == b:
            return False
        self.parent[b] = a
        return True


def spanning_tree(complex_data, reverse=False):
    vertices = list(complex_data["vertices"])
    uf = UnionFind(vertices)
    tree = set()
    for edge in sorted(complex_data["edges"], key=repr, reverse=reverse):
        u, v = complex_data["edges"][edge]
        if uf.union(u, v):
            tree.add(edge)
    if len(tree) != len(vertices) - 1:
        raise ValueError("1-skeleton is disconnected")
    return tree


def _tree_path(complex_data, tree, start, finish):
    adjacency = {v: [] for v in complex_data["vertices"]}
    for edge in tree:
        u, v = complex_data["edges"][edge]
        adjacency[u].append((v, edge, 1))
        adjacency[v].append((u, edge, -1))
    parent = {start: None}
    queue = deque([start])
    while queue and finish not in parent:
        current = queue.popleft()
        for nxt, edge, sign in adjacency[current]:
            if nxt not in parent:
                parent[nxt] = (current, edge, sign)
                queue.append(nxt)
    if finish not in parent:
        raise ValueError("tree path not found")
    path, current = [], finish
    while current != start:
        previous, edge, sign = parent[current]
        path.append((edge, sign))
        current = previous
    return list(reversed(path))


def _inverse(word):
    return tuple(-x for x in reversed(word))


def _reduce(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def _oriented_image(edge, sign, edge_images):
    image = edge_images[edge]
    return image if sign == 1 else _inverse(image)


def _tree_cotree_basis(complex_data, primal_tree):
    """Return leftover-edge basis and exact retraction of all edges to that basis."""
    edges, faces = complex_data["edges"], complex_data["faces"]
    incidences = {edge: [] for edge in edges}
    for face_index, face in enumerate(faces):
        for edge, _sign in face:
            incidences[edge].append(face_index)
    outside = -1
    dual = {i: [] for i in range(len(faces))}
    dual[outside] = []
    for edge, incident_faces in incidences.items():
        if edge in primal_tree:
            continue
        if len(incident_faces) == 1:
            dual[outside].append((incident_faces[0], edge))
            dual[incident_faces[0]].append((outside, edge))
        elif len(incident_faces) == 2:
            a, b = incident_faces
            dual[a].append((b, edge))
            dual[b].append((a, edge))
        else:
            raise ValueError("each edge must be incident to one or two faces")

    parent = {outside: None}
    queue = deque([outside])
    parent_edge = {}
    while queue:
        current = queue.popleft()
        for nxt, edge in sorted(dual[current], key=lambda item: repr(item[1])):
            if nxt not in parent:
                parent[nxt] = current
                parent_edge[nxt] = edge
                queue.append(nxt)
    if len(parent) != len(faces) + 1:
        raise ValueError("dual graph relative to exterior is disconnected")
    dual_tree = set(parent_edge.values())
    if len(dual_tree) != len(faces):
        raise AssertionError("dual spanning tree must contain one edge per face")

    basis_edges = [edge for edge in edges if edge not in primal_tree and edge not in dual_tree]
    basis_index = {edge: i + 1 for i, edge in enumerate(basis_edges)}
    face_for_parent_edge = {edge: face for face, edge in parent_edge.items()}
    cache = {edge: () for edge in primal_tree}
    cache.update({edge: (index,) for edge, index in basis_index.items()})
    active = set()

    def image(edge):
        if edge in cache:
            return cache[edge]
        if edge in active:
            raise AssertionError("cycle in dual elimination dependencies")
        active.add(edge)
        face_index = face_for_parent_edge[edge]
        face = faces[face_index]
        positions = [i for i, (candidate, _sign) in enumerate(face) if candidate == edge]
        if len(positions) != 1:
            raise ValueError("dual parent edge must occur exactly once in its face")
        pos = positions[0]
        parent_sign = face[pos][1]
        before, after = face[:pos], face[pos+1:]
        def recursive_oriented_image(candidate, sign):
            value = image(candidate)
            return value if sign == 1 else _inverse(value)
        a = _reduce(letter for e, sign in before for letter in recursive_oriented_image(e, sign))
        b = _reduce(letter for e, sign in after for letter in recursive_oriented_image(e, sign))
        if parent_sign == 1:
            value = _reduce(_inverse(a) + _inverse(b))
        else:
            value = _reduce(b + a)
        active.remove(edge)
        cache[edge] = value
        return value

    edge_images = cache
    for edge in dual_tree:
        image(edge)
    if set(cache) != set(edges):
        raise AssertionError("not every edge received a basis image")
    return {
        "basis_edges": basis_edges,
        "edge_images": cache,
        "primal_tree": primal_tree,
        "dual_tree": dual_tree,
    }


def _basis_change(complex_data, source, target):
    root = min(complex_data["vertices"], key=repr)
    source_basis = source["basis_edges"]
    target_images = target["edge_images"]
    mapping = {}
    for index, edge in enumerate(source_basis, 1):
        u, v = complex_data["edges"][edge]
        loop = _tree_path(complex_data, source["primal_tree"], root, u)
        loop.append((edge, 1))
        loop.extend((e, -sign) for e, sign in reversed(
            _tree_path(complex_data, source["primal_tree"], root, v)
        ))
        word = _reduce(letter for e, sign in loop
                       for letter in _oriented_image(e, sign, target_images))
        mapping[index] = word
    return mapping


def _substitute(word, mapping):
    return _reduce(letter for symbol in word
                   for letter in (mapping[abs(symbol)] if symbol > 0
                                  else _inverse(mapping[abs(symbol)])))


def _certificate(complex_data):
    tree_a = spanning_tree(complex_data, reverse=False)
    tree_b = spanning_tree(complex_data, reverse=True)
    if tree_a == tree_b:
        raise AssertionError("the two deterministic primal spanning trees coincide")
    decomposition_a = _tree_cotree_basis(complex_data, tree_a)
    decomposition_b = _tree_cotree_basis(complex_data, tree_b)
    phi = _basis_change(complex_data, decomposition_a, decomposition_b)
    psi = _basis_change(complex_data, decomposition_b, decomposition_a)
    rank = len(decomposition_a["basis_edges"])
    if len(decomposition_b["basis_edges"]) != rank:
        raise AssertionError("tree-cotree decompositions have different ranks")
    for generator in range(1, rank + 1):
        if _substitute(phi[generator], psi) != (generator,):
            raise AssertionError(f"reverse composition failed on generator {generator}")
        if _substitute(psi[generator], phi) != (generator,):
            raise AssertionError(f"forward composition failed on generator {generator}")
    return {
        "rank": rank,
        "vertices": len(complex_data["vertices"]),
        "edges": len(complex_data["edges"]),
        "faces": len(complex_data["faces"]),
        "tree_a_edges": len(tree_a),
        "tree_b_edges": len(tree_b),
        "dual_tree_a_edges": len(decomposition_a["dual_tree"]),
        "dual_tree_b_edges": len(decomposition_b["dual_tree"]),
        "tree_symmetric_difference": len(tree_a ^ tree_b),
        "source_basis_edges": decomposition_a["basis_edges"],
        "target_basis_edges": decomposition_b["basis_edges"],
        "source_to_target_nielsen_map": {str(k): list(v) for k, v in phi.items()},
        "target_to_source_inverse_map": {str(k): list(v) for k, v in psi.items()},
        "inverse_composition_verified_on_all_generators": True,
        "interpretation": (
            "Two tree-cotree decompositions of the same connected surface "
            "with boundary yield explicit free bases; mutually inverse "
            "substitutions verify their Nielsen equivalence."
        ),
        "scope": "the AH.386 four-pants quotient CW complex and the two displayed tree-cotree decompositions",
    }


def verify():
    pants_result = AH386.verify()["four_pants_two_cycle_graph"]
    surfaces, gluings = AH386._graph_fixture()
    quotient = AH385.quotient_graph_of_surfaces(
        surfaces, gluings, [0] * len(gluings), pants_result["boundary_map_degrees"]
    )
    certificate = _certificate(quotient["complex"])
    assert certificate["rank"] == 5
    assert certificate["rank"] == certificate["edges"] - certificate["vertices"] + 1 - certificate["faces"]
    assert certificate["inverse_composition_verified_on_all_generators"]
    return {"four_pants_two_cycle_graph_basis_change": certificate}


if __name__ == "__main__":
    print(verify())
