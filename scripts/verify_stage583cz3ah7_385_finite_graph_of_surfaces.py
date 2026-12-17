#!/usr/bin/env python3
"""AH.7.385: graph-of-spaces presentations for finite graphs of surfaces."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH381 = _load("verify_stage583cz3ah7_381_fundamental_group_presentations.py", "ah7385_381")
AH382 = _load("verify_stage583cz3ah7_382_van_kampen_pushout.py", "ah7385_382")
AH383 = _load("verify_stage583cz3ah7_383_geometric_algebraic_presentation_comparison.py", "ah7385_383")
AH379 = AH381.AH379
AH377 = AH381.AH377


class UnionFind:
    def __init__(self):
        self.parent = {}
    def add(self, x):
        self.parent.setdefault(x, x)
    def find(self, x):
        self.add(x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def _graph_tree(vertex_count, gluings):
    adjacency = [[] for _ in range(vertex_count)]
    for index, edge in enumerate(gluings):
        u, v = edge["left"], edge["right"]
        if not (0 <= u < vertex_count and 0 <= v < vertex_count) or u == v:
            raise ValueError("gluing edges must join two distinct valid vertex spaces")
        adjacency[u].append((v, index))
        adjacency[v].append((u, index))
    reached = {0}
    queue = [0]
    tree_edges = set()
    for u in queue:
        for v, edge_index in adjacency[u]:
            if v not in reached:
                reached.add(v)
                queue.append(v)
                tree_edges.add(edge_index)
    if len(reached) != vertex_count:
        raise ValueError("the graph of vertex spaces must be connected")
    return tree_edges


def graph_of_surfaces_presentation(surfaces, gluings, degrees=None, tree_edges=None, local_trees=None):
    """Presentation from vertex groups, edge maps, a maximal tree and stable letters.

    Each gluing record has left/right vertex indices and boundary component indices.
    """
    if len(surfaces) < 2 or not gluings:
        raise ValueError("at least two surfaces and one gluing edge are required")
    if degrees is None:
        degrees = [-1] * len(gluings)
    if len(degrees) != len(gluings) or any(x not in (-1, 1) for x in degrees):
        raise ValueError("one boundary degree (+1 or -1) is required per gluing")
    if tree_edges is None:
        tree_edges = _graph_tree(len(surfaces), gluings)
    else:
        tree_edges = set(tree_edges)
        if len(tree_edges) != len(surfaces) - 1 or any(
            not isinstance(i, int) or i < 0 or i >= len(gluings) for i in tree_edges
        ):
            raise ValueError("tree_edges must contain exactly V-1 valid gluing indices")
        parent = list(range(len(surfaces)))
        def find(vertex):
            while parent[vertex] != vertex:
                parent[vertex] = parent[parent[vertex]]
                vertex = parent[vertex]
            return vertex
        for edge_index in tree_edges:
            edge = gluings[edge_index]
            a, b = find(edge["left"]), find(edge["right"])
            if a == b:
                raise ValueError("tree_edges contains a cycle")
            parent[a] = b
        if len({find(i) for i in range(len(surfaces))}) != 1:
            raise ValueError("tree_edges is not connected")
    if local_trees is not None and len(local_trees) != len(surfaces):
        raise ValueError("one local spanning tree is required per vertex surface")
    presentations = [
        AH381.cellular_fundamental_group(
            surface, None if local_trees is None else local_trees[i]
        )
        for i, surface in enumerate(surfaces)
    ]
    loops = [AH382.based_boundary_words(s, p, f"V{i}")
             for i, (s, p) in enumerate(zip(surfaces, presentations))]
    used = [set() for _ in surfaces]
    for edge in gluings:
        u, v = edge["left"], edge["right"]
        a, b = edge["left_boundary"], edge["right_boundary"]
        if not (0 <= a < len(loops[u]) and 0 <= b < len(loops[v])):
            raise ValueError("boundary component index out of range")
        if a in used[u] or b in used[v]:
            raise ValueError("a boundary component cannot be paired more than once")
        used[u].add(a)
        used[v].add(b)

    renames = []
    generators = []
    relators = []
    for i, presentation in enumerate(presentations):
        ids = [item["id"] for item in presentation["generators"]]
        rename = {g: f"V{i}_{g}" for g in ids}
        renames.append(rename)
        generators.extend(rename[g] for g in ids)
        for relator in presentation["relators"]:
            relators.append({"source": f"vertex_{i}",
                             "word": AH382._rename_word(relator["word"], rename)})

    stable_letters = []
    edge_relations = []
    for index, (edge, degree) in enumerate(zip(gluings, degrees)):
        u, v = edge["left"], edge["right"]
        left_word = loops[u][edge["left_boundary"]]["word"]
        right_word = loops[v][edge["right_boundary"]]["word"]
        # based_boundary_words already applies the same V{i}_ prefix used
        # for the vertex presentation generators above.
        right_image = right_word if degree == 1 else AH382._inverse(right_word)
        stable = None
        if index in tree_edges:
            relation = AH382._multiply(left_word, AH382._inverse(right_image))
        else:
            stable = f"t{len(stable_letters)+1}"
            stable_letters.append(stable)
            generators.append(stable)
            relation = AH382._multiply([(stable, 1)], left_word,
                                       [(stable, -1)], AH382._inverse(right_image))
        relators.append({"source": "edge_identification", "edge": index,
                         "stable_letter": stable, "word": relation})
        edge_relations.append({"edge": index, "tree_edge": index in tree_edges,
                               "stable_letter": stable, "word": relation})
    return {
        "generators": generators, "relators": relators,
        "stable_letters": stable_letters, "tree_edges": sorted(tree_edges),
        "edge_relations": edge_relations,
        "graph": {"vertices": len(surfaces), "edges": len(gluings),
                  "cycle_rank": len(gluings)-len(surfaces)+1},
        "scope": "connected finite graph of connected polygonal surface spaces with paired boundary circles"
    }


def quotient_graph_of_surfaces(surfaces, gluings, offsets=None, degrees=None):
    """Construct the finite CW quotient for a connected graph of surface gluings."""
    if len(surfaces) < 2 or not gluings:
        raise ValueError("at least two surfaces and one gluing edge are required")
    _graph_tree(len(surfaces), gluings)
    offsets = offsets if offsets is not None else [0] * len(gluings)
    degrees = degrees if degrees is not None else [-1] * len(gluings)
    if len(offsets) != len(gluings):
        raise ValueError("one cyclic offset is required per gluing")
    if len(degrees) != len(gluings) or any(d not in (-1, 1) for d in degrees):
        raise ValueError("one boundary degree (+1 or -1) is required per gluing")
    for surface in surfaces:
        AH377.classify_surface(surface)

    vu, eu = UnionFind(), UnionFind()
    tagged_faces = []
    boundary_data = []
    for i, surface in enumerate(surfaces):
        for v in surface["vertices"]:
            vu.add((i, v))
        for e in surface["edges"]:
            eu.add((i, e))
        tagged_faces.extend((i, face) for face in surface["faces"])
        boundary_data.append(surface.get("boundary_components", []))

    used = [set() for _ in surfaces]
    for edge, offset, degree in zip(gluings, offsets, degrees):
        u, v = edge["left"], edge["right"]
        a, b = edge["left_boundary"], edge["right_boundary"]
        if not (0 <= a < len(boundary_data[u]) and 0 <= b < len(boundary_data[v])):
            raise ValueError("boundary component index out of range")
        if a in used[u] or b in used[v]:
            raise ValueError("a boundary component cannot be paired more than once")
        used[u].add(a)
        used[v].add(b)
        lc, rc = boundary_data[u][a], boundary_data[v][b]
        n = len(lc["edges"])
        if n != len(rc["edges"]):
            raise ValueError("boundary cycles must have equal subdivisions; refine first")
        if not isinstance(offset, int) or not 0 <= offset < n:
            raise ValueError("offset must be an integer in the cyclic range")
        for j in range(n):
            if degree == -1:
                target_vertex = (offset-j) % n
                target_edge = (offset-j-1) % n
            else:
                target_vertex = (offset+j) % n
                target_edge = (offset+j) % n
            vu.union((u, lc["vertices"][j]), (v, rc["vertices"][target_vertex]))
            eu.union((u, lc["edges"][j]), (v, rc["edges"][target_edge]))

    classes = {}
    for i, surface in enumerate(surfaces):
        for e, ends in surface["edges"].items():
            classes.setdefault(eu.find((i, e)), []).append((i, e))
    def endpoints(tag):
        i, e = tag
        x, y = surfaces[i]["edges"][e]
        return vu.find((i, x)), vu.find((i, y))
    qedges = {}
    for root, members in classes.items():
        base = endpoints(members[0])
        for member in members[1:]:
            if endpoints(member) not in (base, base[::-1]):
                raise ValueError("identified edge endpoints are incompatible")
        qedges[root] = base
    qfaces = []
    for i, face in tagged_faces:
        rewritten = []
        for eid, sign in face:
            root = eu.find((i, eid))
            base_tag = classes[root][0]
            same = endpoints((i, eid)) == endpoints(base_tag)
            rewritten.append((root, sign if same else -sign))
        qfaces.append(rewritten)
    qvertices = sorted({vu.find((i, v)) for i, s in enumerate(surfaces)
                        for v in s["vertices"]}, key=repr)
    quotient = {"vertices": qvertices, "edges": qedges, "faces": qfaces}
    quotient["boundary_components"] = AH379.derive_boundary_components(quotient)
    classification = AH377.classify_surface(quotient)
    return {"complex": quotient, "classification": classification,
            "euler_characteristic": classification["counts"]["euler_characteristic"]}


def _abelianized_rank(presentation):
    names = presentation["generators"]
    rows = []
    for relator in presentation["relators"]:
        row = [0] * len(names)
        for g, exponent in relator["word"]:
            row[names.index(g)] += exponent
        rows.append(row)
    return len(names) - AH381._matrix_rank(rows, len(names))


def compare_graph(surfaces, gluings, offsets=None, degrees=None):
    degrees = degrees if degrees is not None else [-1] * len(gluings)
    quotient = quotient_graph_of_surfaces(surfaces, gluings, offsets, degrees)
    geometric = AH381.cellular_fundamental_group(quotient["complex"])
    algebraic = graph_of_surfaces_presentation(surfaces, gluings, degrees)
    gs = AH383._canonical_signature(geometric)
    als = AH383._canonical_signature(algebraic)
    return {
        "geometric": gs, "graph_of_spaces": als,
        "same_reduced_signature": gs["generator_count"] == als["generator_count"]
            and gs["relator_count"] == als["relator_count"]
            and gs["relators"] == als["relators"]
            and gs["abelianized_rank"] == als["abelianized_rank"],
        "abelianized_rank": _abelianized_rank(algebraic),
        "stable_letters": algebraic["stable_letters"],
        "graph": algebraic["graph"],
        "surface_classification": quotient["classification"]["classification"],
        "euler_characteristic": quotient["euler_characteristic"]
    }


def verify():
    # Triangle graph: three annuli, one boundary circle on each end of each
    # annulus, with three pairwise gluings. The graph has cycle rank one.
    surfaces = [AH379._annulus(f"tri{i}") for i in range(3)]
    gluings = [
        {"left": 0, "right": 1, "left_boundary": 0, "right_boundary": 0},
        {"left": 1, "right": 2, "left_boundary": 1, "right_boundary": 0},
        {"left": 2, "right": 0, "left_boundary": 1, "right_boundary": 1},
    ]
    result = compare_graph(surfaces, gluings, [0, 0, 0], [1, -1, -1])
    assert result["graph"]["cycle_rank"] == 1
    assert len(result["stable_letters"]) == 1
    assert result["surface_classification"] == {"type": "orientable", "genus": 1}, result
    assert result["euler_characteristic"] == 0
    assert result["abelianized_rank"] == 2
    assert result["same_reduced_signature"], result

    # A tree-shaped chain of three annuli has no stable letters.
    chain_surfaces = [AH379._annulus(f"chain{i}") for i in range(3)]
    chain = [
        {"left": 0, "right": 1, "left_boundary": 0, "right_boundary": 0},
        {"left": 1, "right": 2, "left_boundary": 1, "right_boundary": 0},
    ]
    tree_result = compare_graph(chain_surfaces, chain, [0, 0], [-1, -1])
    assert tree_result["stable_letters"] == []
    assert tree_result["surface_classification"] == {"type": "orientable", "genus": 0}
    assert tree_result["euler_characteristic"] == 0
    assert tree_result["abelianized_rank"] == 1
    assert tree_result["same_reduced_signature"], tree_result
    return {"triangle_cycle": result, "three_vertex_tree": tree_result,
            "status": "three-space graph presentations match quotient-CW signatures",
            "scope": "three annular vertex spaces in a triangle cycle and a tree-shaped chain"}


if __name__ == "__main__":
    print(verify())
