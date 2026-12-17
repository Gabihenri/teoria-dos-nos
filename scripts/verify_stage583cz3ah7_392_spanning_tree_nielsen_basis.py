#!/usr/bin/env python3
"""AH.7.392: explicit Nielsen basis change induced by two spanning trees."""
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
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a == b:
            return False
        self.parent[b] = a
        return True


def spanning_tree(complex_data, reverse=False):
    vertices = list(complex_data["vertices"])
    edges = complex_data["edges"]
    uf = UnionFind(vertices)
    ordered = sorted(edges, key=lambda e: repr(e), reverse=reverse)
    tree = set()
    for edge in ordered:
        u, v = edges[edge]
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
    path = []
    current = finish
    while current != start:
        previous, edge, sign = parent[current]
        path.append((edge, sign))
        current = previous
    return list(reversed(path))


def _inverse(word):
    return tuple((-letter for letter in reversed(word)))


def _reduce(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def _basis(tree, complex_data):
    edges = complex_data["edges"]
    non_tree = [edge for edge in edges if edge not in tree]
    return non_tree, {edge: i + 1 for i, edge in enumerate(non_tree)}


def _map_between(source_tree, target_tree, complex_data):
    edges = complex_data["edges"]
    source_edges, _ = _basis(source_tree, complex_data)
    target_edges, target_index = _basis(target_tree, complex_data)
    root = min(complex_data["vertices"], key=repr)
    mapping = {}
    for edge in source_edges:
        u, v = edges[edge]
        loop = _tree_path(complex_data, source_tree, root, u)
        loop.append((edge, 1))
        loop.extend(_inverse(tuple(_signed_index for _signed_index in (
            target_index.get(e, 0) * sign for e, sign in
            _tree_path(complex_data, source_tree, root, v)
        ))))
        # Rebuild the loop path with source-tree edge labels, then read it in target basis.
        path = _tree_path(complex_data, source_tree, root, u)
        path.append((edge, 1))
        path.extend((e, -sign) for e, sign in reversed(
            _tree_path(complex_data, source_tree, root, v)
        ))
        word = []
        for e, sign in path:
            if e not in target_tree:
                word.append(sign * target_index[e])
        mapping[source_edges.index(edge) + 1] = _reduce(word)
    return mapping


def _substitute(word, mapping):
    result = []
    for letter in word:
        image = mapping[abs(letter)]
        if letter < 0:
            image = _inverse(image)
        result.extend(image)
    return _reduce(result)


def _certificate(complex_data):
    tree_a = spanning_tree(complex_data, reverse=False)
    tree_b = spanning_tree(complex_data, reverse=True)
    if tree_a == tree_b:
        raise AssertionError("the two deterministic spanning-tree choices unexpectedly coincide")
    edges_a, _ = _basis(tree_a, complex_data)
    edges_b, _ = _basis(tree_b, complex_data)
    if len(edges_a) != len(edges_b):
        raise AssertionError("spanning-tree bases have different ranks")
    phi = _map_between(tree_a, tree_b, complex_data)
    psi = _map_between(tree_b, tree_a, complex_data)
    rank = len(edges_a)
    forward_checks = {}
    inverse_checks = {}
    for generator in range(1, rank + 1):
        forward_checks[str(generator)] = list(phi[generator])
        inverse_checks[str(generator)] = list(psi[generator])
        if _substitute(phi[generator], psi) != (generator,):
            raise AssertionError(f"inverse composition failed on source generator {generator}")
        if _substitute(psi[generator], phi) != (generator,):
            raise AssertionError(f"inverse composition failed on target generator {generator}")
    return {
        "rank": rank,
        "vertices": len(complex_data["vertices"]),
        "edges": len(complex_data["edges"]),
        "tree_a_edges": len(tree_a),
        "tree_b_edges": len(tree_b),
        "tree_symmetric_difference": len(tree_a ^ tree_b),
        "source_non_tree_edges": edges_a,
        "target_non_tree_edges": edges_b,
        "source_to_target_nielsen_map": {str(k): list(v) for k, v in phi.items()},
        "target_to_source_inverse_map": {str(k): list(v) for k, v in psi.items()},
        "inverse_composition_verified_on_all_generators": True,
        "interpretation": (
            "The two free bases of the same connected 1-skeleton, induced by "
            "the two displayed spanning trees, are related by mutually inverse "
            "explicit free-group substitutions. These are Nielsen-equivalent bases."
        ),
        "scope": "the AH.386 four-pants quotient CW 1-skeleton and these two spanning trees",
    }


def verify():
    pants_result = AH386.verify()["four_pants_two_cycle_graph"]
    surfaces, gluings = AH386._graph_fixture()
    quotient = AH385.quotient_graph_of_surfaces(
        surfaces, gluings, [0] * len(gluings), pants_result["boundary_map_degrees"]
    )
    certificate = _certificate(quotient["complex"])
    assert certificate["rank"] == 5
    assert certificate["inverse_composition_verified_on_all_generators"]
    return {"four_pants_two_cycle_graph_basis_change": certificate}


if __name__ == "__main__":
    print(verify())
