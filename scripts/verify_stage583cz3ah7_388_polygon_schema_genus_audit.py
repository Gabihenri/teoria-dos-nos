#!/usr/bin/env python3
"""AH.7.388: polygon-schema genus audit for different one-relator bases."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH387 = _load("verify_stage583cz3ah7_387_rank_three_mixed_surface_graph.py", "ah7388_387")


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def polygon_schema_invariants(relator):
    """Compute the vertex quotient and Euler characteristic of a paired polygon.

    Input is a cyclic word [(generator, +/-1), ...]. Each generator must occur
    exactly twice, once in each orientation. Oppositely oriented sides are
    paired by the usual polygon-edge identifications.
    """
    word = list(relator)
    if not word or len(word) % 2:
        raise ValueError("a polygon relator must have positive even length")
    occurrences = {}
    for index, (generator, exponent) in enumerate(word):
        if exponent not in (-1, 1):
            raise ValueError("polygon sides must occur with exponent +1 or -1")
        occurrences.setdefault(generator, []).append((index, exponent))
    for generator, entries in occurrences.items():
        if len(entries) != 2 or {entries[0][1], entries[1][1]} != {-1, 1}:
            raise ValueError(f"generator {generator} must occur exactly twice with opposite signs")

    n = len(word)
    uf = UnionFind(n)
    for entries in occurrences.values():
        positive = next(index for index, sign in entries if sign == 1)
        negative = next(index for index, sign in entries if sign == -1)
        # Positive edge p is identified with negative edge q in reverse:
        # initial(p)~terminal(q), terminal(p)~initial(q).
        uf.union(positive, (negative + 1) % n)
        uf.union((positive + 1) % n, negative)

    vertex_count = len({uf.find(i) for i in range(n)})
    edge_count = len(occurrences)
    face_count = 1
    chi = vertex_count - edge_count + face_count
    numerator = 2 - chi
    genus = numerator // 2 if numerator >= 0 and numerator % 2 == 0 else None
    return {
        "vertex_classes": vertex_count,
        "edge_classes": edge_count,
        "face_classes": face_count,
        "euler_characteristic": chi,
        "orientable_genus_from_polygon_schema": genus,
        "one_vertex_schema": vertex_count == 1,
        "generator_occurrences": {g: len(items) for g, items in occurrences.items()},
    }


def verify():
    data = AH387.verify()["mixed_five_vertex_graph"]
    geometric_word = data["geometric"]["relators"][0]
    algebraic_word = data["graph_of_spaces"]["relators"][0]
    geometric = polygon_schema_invariants(geometric_word)
    algebraic = polygon_schema_invariants(algebraic_word)

    for label, result in (("geometric", geometric), ("graph_of_spaces", algebraic)):
        assert result["one_vertex_schema"], (label, result)
        assert result["edge_classes"] == 6, (label, result)
        assert result["euler_characteristic"] == -4, (label, result)
        assert result["orientable_genus_from_polygon_schema"] == 3, (label, result)

    assert geometric["orientable_genus_from_polygon_schema"] == algebraic["orientable_genus_from_polygon_schema"]
    return {
        "geometric_relator_schema": geometric,
        "graph_of_spaces_relator_schema": algebraic,
        "same_surface_schema_type": True,
        "interpretation": (
            "The words differ in the chosen generators, but each polygon pairing "
            "is a one-vertex orientable genus-three schema. Their mismatch under "
            "cyclic rotation/inversion alone is not evidence of non-isomorphic groups."
        ),
        "status": "both presentations independently encode the closed orientable genus-three surface group",
        "scope": "the two concrete one-relator presentations produced by AH.7.387",
        "caveat": (
            "This verifies the polygonal surface type of each relator. It does not "
            "produce an explicit sequence of Nielsen transformations between the "
            "two words or a general presentation-equivalence algorithm."
        ),
    }


if __name__ == "__main__":
    print(verify())
