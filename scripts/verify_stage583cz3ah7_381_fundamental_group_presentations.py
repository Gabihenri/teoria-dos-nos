#!/usr/bin/env python3
"""AH.7.381: cellular presentations of fundamental groups of glued surfaces.

A spanning tree in the 1-skeleton kills tree-edge generators. Every remaining
oriented edge is a generator and every 2-cell attaching walk is a relator.
The resulting finite presentation presents pi_1 for a connected CW complex.
"""
import importlib.util
from collections import deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7381_379", HERE / "verify_stage583cz3ah7_379_gluing_surface_classification.py"
)
AH379 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH379)
SPEC2 = importlib.util.spec_from_file_location(
    "ah7381_377", HERE / "verify_stage583cz3ah7_377_surface_classification.py"
)
AH377 = importlib.util.module_from_spec(SPEC2)
SPEC2.loader.exec_module(AH377)


def _edge_word(complex_data, tree_edges):
    adjacency = {v: [] for v in complex_data["vertices"]}
    for edge, (u, v) in complex_data["edges"].items():
        adjacency[u].append((v, edge, 1))
        adjacency[v].append((u, edge, -1))
    if not adjacency:
        raise ValueError("1-skeleton has no vertices")
    root = min(adjacency, key=repr)
    parent = {root: None}
    queue = deque([root])
    selected = set()
    while queue:
        vertex = queue.popleft()
        for neighbor, edge, _sign in sorted(adjacency[vertex], key=lambda x: repr(x[1])):
            if neighbor not in parent:
                parent[neighbor] = vertex
                selected.add(edge)
                queue.append(neighbor)
    if len(parent) != len(adjacency):
        raise ValueError("1-skeleton must be connected")
    return selected, root


def _reduce_word(word):
    reduced = []
    for generator, exponent in word:
        if reduced and reduced[-1][0] == generator:
            total = reduced[-1][1] + exponent
            reduced.pop()
            if total:
                reduced.append((generator, total))
        elif exponent:
            reduced.append((generator, exponent))
    return reduced


def cellular_fundamental_group(complex_data, tree_edges=None):
    """Return a finite presentation of pi_1 and boundary-loop words."""
    audit = AH377.classify_surface(complex_data)
    canonical_tree, basepoint = _edge_word(complex_data, None)
    if tree_edges is None:
        tree_edges = canonical_tree
    else:
        tree_edges = set(tree_edges)
        if len(tree_edges) != len(complex_data["vertices"]) - 1 or not tree_edges.issubset(complex_data["edges"]):
            raise ValueError("tree_edges must contain V-1 valid edge identifiers")
        parent = {vertex: vertex for vertex in complex_data["vertices"]}
        def find(vertex):
            while parent[vertex] != vertex:
                parent[vertex] = parent[parent[vertex]]
                vertex = parent[vertex]
            return vertex
        for edge in tree_edges:
            u, v = complex_data["edges"][edge]
            a, b = find(u), find(v)
            if a == b:
                raise ValueError("tree_edges contains a cycle")
            parent[a] = b
        if len({find(vertex) for vertex in complex_data["vertices"]}) != 1:
            raise ValueError("tree_edges is not connected")
    generators = [edge for edge in complex_data["edges"] if edge not in tree_edges]
    generator_index = {edge: f"g{i+1}" for i, edge in enumerate(generators)}

    relators = []
    for face_index, face in enumerate(complex_data["faces"]):
        word = []
        for edge, sign in face:
            if edge in tree_edges:
                continue
            word.append((generator_index[edge], sign))
        relators.append({"face": face_index, "word": _reduce_word(word)})

    boundary_words = []
    for component_index, component in enumerate(complex_data.get("boundary_components", [])):
        word = []
        vertices = component["vertices"]
        edges = component["edges"]
        if len(vertices) != len(edges):
            raise ValueError("boundary component must list one edge per cyclic vertex")
        for i, edge in enumerate(edges):
            start, end = vertices[i], vertices[(i + 1) % len(vertices)]
            u, v = complex_data["edges"][edge]
            if (u, v) == (start, end):
                sign = 1
            elif (u, v) == (end, start):
                sign = -1
            else:
                raise ValueError("boundary edge endpoints do not match its cyclic order")
            if edge in tree_edges:
                continue
            word.append((generator_index[edge], sign))
        boundary_words.append({
            "component": component_index,
            "word": _reduce_word(word),
            "edge_count": len(component["edges"]),
        })

    return {
        "basepoint": basepoint,
        "generators": [{"id": generator_index[e], "edge": e} for e in generators],
        "relators": relators,
        "boundary_loop_words": boundary_words,
        "surface_classification": audit["classification"],
        "presentation_convention": "one generator per non-tree edge; one relator per 2-cell attaching word",
        "scope": "finite connected polygonal CW complexes validated as compact surfaces",
    }


def _matrix_rank(matrix, columns):
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    rows = len(a)
    pivot_row = 0
    for col in range(columns):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor*y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def first_betti_number(complex_data):
    """Compute rank H_1(-; Q) from cellular boundary maps."""
    vertices = complex_data["vertices"]
    edges = list(complex_data["edges"])
    faces = complex_data["faces"]
    vertex_index = {v: i for i, v in enumerate(vertices)}
    edge_index = {e: i for i, e in enumerate(edges)}

    d1 = [[0 for _ in edges] for _ in vertices]
    for edge, (u, v) in complex_data["edges"].items():
        d1[vertex_index[u]][edge_index[edge]] -= 1
        d1[vertex_index[v]][edge_index[edge]] += 1

    d2 = [[0 for _ in faces] for _ in edges]
    for fi, face in enumerate(faces):
        for edge, sign in face:
            d2[edge_index[edge]][fi] += sign

    rank_d1 = _matrix_rank(d1, len(edges))
    rank_d2 = _matrix_rank(d2, len(faces))
    if rank_d1 + rank_d2 > len(edges):
        raise AssertionError("cellular boundary maps violate d1*d2=0")
    return {
        "b1_over_Q": len(edges) - rank_d1 - rank_d2,
        "rank_d1": rank_d1,
        "rank_d2": rank_d2,
        "chain_dimensions": {"C0": len(vertices), "C1": len(edges), "C2": len(faces)},
    }


def verify():
    disk = AH379._polygon("disk", 4)
    annulus = AH379._annulus("ann")
    torus = AH377._square_torus()
    sphere = AH379.quotient_surface_complex(
        AH379._polygon("s1", 4), AH379._polygon("s2", 4), [(0, 0)]
    )["complex"]
    capped_annulus = AH379.quotient_surface_complex(
        AH379._annulus("ca"), AH379._polygon("cap", 4), [(0, 0)], [1]
    )["complex"]

    examples = {
        "disk": (disk, 0),
        "annulus": (annulus, 1),
        "sphere_from_gluing": (sphere, 0),
        "torus": (torus, 2),
        "annulus_capped_by_disk": (capped_annulus, 0),
    }
    results = {}
    for name, (complex_data, expected_b1) in examples.items():
        presentation = cellular_fundamental_group(complex_data)
        homology = first_betti_number(complex_data)
        assert homology["b1_over_Q"] == expected_b1, (name, homology)
        results[name] = {
            "generator_count": len(presentation["generators"]),
            "relator_count": len(presentation["relators"]),
            "b1_over_Q": homology["b1_over_Q"],
            "classification": presentation["surface_classification"],
            "presentation": {
                "generators": presentation["generators"],
                "relators": presentation["relators"],
            },
        }

    # The square torus has the standard one-vertex cellular presentation.
    torus_presentation = cellular_fundamental_group(torus)
    assert len(torus_presentation["generators"]) == 2
    assert len(torus_presentation["relators"]) == 1
    assert torus_presentation["relators"][0]["word"] == [
        ("g1", 1), ("g2", 1), ("g1", -1), ("g2", -1)
    ]
    return {
        "examples": results,
        "torus_relation": torus_presentation["relators"][0]["word"],
        "status": "cellular group presentations and rational first Betti numbers verified",
        "scope": "presentation extraction is exact; no general word-problem or Tietze simplifier is claimed",
    }


if __name__ == "__main__":
    print(verify())
