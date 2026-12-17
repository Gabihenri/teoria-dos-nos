#!/usr/bin/env python3
"""AH.7.393: transport and compare vertex-boundary inclusions in the quotient CW group."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7393_386")
AH385 = AH386.AH385
AH392 = _load("verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py", "ah7393_392")


class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, item):
        self.parent.setdefault(item, item)
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a != b:
            self.parent[b] = a


def quotient_edge_provenance(surfaces, gluings, offsets, degrees):
    """Reconstruct AH.385's quotient edge classes and oriented tagged-edge map."""
    vu, eu = UnionFind(), UnionFind()
    for i, surface in enumerate(surfaces):
        for vertex in surface["vertices"]:
            vu.find((i, vertex))
        for edge in surface["edges"]:
            eu.find((i, edge))
    for gluing, offset, degree in zip(gluings, offsets, degrees):
        u, v = gluing["left"], gluing["right"]
        lc = surfaces[u]["boundary_components"][gluing["left_boundary"]]
        rc = surfaces[v]["boundary_components"][gluing["right_boundary"]]
        n = len(lc["edges"])
        if n != len(rc["edges"]):
            raise ValueError("paired boundary subdivisions differ")
        for j in range(n):
            if degree == -1:
                target_vertex = (offset - j) % n
                target_edge = (offset - j - 1) % n
            else:
                target_vertex = (offset + j) % n
                target_edge = (offset + j) % n
            vu.union((u, lc["vertices"][j]), (v, rc["vertices"][target_vertex]))
            eu.union((u, lc["edges"][j]), (v, rc["edges"][target_edge]))

    classes = {}
    for i, surface in enumerate(surfaces):
        for edge in surface["edges"]:
            classes.setdefault(eu.find((i, edge)), []).append((i, edge))

    def endpoints(tag):
        i, edge = tag
        a, b = surfaces[i]["edges"][edge]
        return vu.find((i, a)), vu.find((i, b))

    representative = {}
    for root, members in classes.items():
        base = endpoints(members[0])
        for member in members[1:]:
            current = endpoints(member)
            if current == base:
                sign = 1
            elif current == base[::-1]:
                sign = -1
            else:
                raise AssertionError("edge-class endpoint mismatch")
            representative[member] = (root, sign)
        representative[members[0]] = (root, 1)
    return representative


def _inverse(word):
    return tuple(-x for x in reversed(word))


def _reduce(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def _translate_tagged_walk(walk, provenance, edge_images):
    result = []
    for vertex_index, edge, sign in walk:
        quotient_edge, identification_sign = provenance[(vertex_index, edge)]
        image = edge_images[quotient_edge]
        image = image if sign * identification_sign == 1 else _inverse(image)
        result.extend(image)
    return _reduce(result)


def _boundary_walk(vertex_index, component, provenance, edge_images):
    return _translate_tagged_walk(
        [(vertex_index, edge, 1) for edge in component["edges"]],
        provenance,
        edge_images,
    )


def _path_walk(vertex_index, surface, start, finish):
    tree, root = AH385.AH381._edge_word(surface, None)
    path = AH392._tree_path(surface, tree, start, finish)
    return [(vertex_index, edge, sign) for edge, sign in path]


def _based_boundary_word(vertex_index, surface, component, quotient, primal_tree,
                         provenance, edge_images):
    root = min(quotient["vertices"], key=repr)
    start = component["vertices"][0]
    target = (vertex_index, start)
    target_class = None
    # Locate the quotient vertex represented by this tagged surface vertex.
    # Reconstruct vertex classes from the provenance's edge endpoints.
    # The tree path is computed in the quotient using the same tagged vertex key.
    # AH.385 stores quotient vertices as union-find representatives.
    # Derive that representative from an incident boundary edge endpoint.
    for edge in component["edges"]:
        qedge, _ = provenance[(vertex_index, edge)]
        break
    # Find the quotient vertex by matching the tagged vertex against quotient endpoints.
    for qvertex in quotient["vertices"]:
        if qvertex == target or qvertex == (vertex_index, start):
            target_class = qvertex
            break
    if target_class is None:
        # quotient vertex representatives are union-find roots; find via endpoint incidence
        for qedge, ends in quotient["edges"].items():
            for endpoint in ends:
                if endpoint == target:
                    target_class = endpoint
                    break
            if target_class is not None:
                break
    if target_class is None:
        raise ValueError("could not resolve boundary start vertex in quotient")
    connector = AH392._tree_path(quotient, primal_tree, root, target_class)
    connector_word = _translate_tagged_walk(
        [(0, edge, sign) for edge, sign in connector], provenance, edge_images
    )
    boundary_word = _boundary_walk(vertex_index, component, provenance, edge_images)
    return _reduce(connector_word + boundary_word + _inverse(connector_word))


def verify():
    surfaces, gluings = AH386._graph_fixture()
    fixture = AH386.verify()["four_pants_two_cycle_graph"]
    offsets = [0] * len(gluings)
    degrees = fixture["boundary_map_degrees"]
    quotient_result = AH385.quotient_graph_of_surfaces(surfaces, gluings, offsets, degrees)
    quotient = quotient_result["complex"]
    primal_tree = AH392.spanning_tree(quotient, reverse=False)
    decomposition = AH392._tree_cotree_basis(quotient, primal_tree)
    provenance = quotient_edge_provenance(surfaces, gluings, offsets, degrees)

    # Map each boundary cycle to the same global quotient basepoint. The two
    # sides of a gluing must represent the same based loop, with the supplied
    # degree accounting for the orientation reversal.
    records = []
    for index, (gluing, degree) in enumerate(zip(gluings, degrees)):
        left = surfaces[gluing["left"]]["boundary_components"][gluing["left_boundary"]]
        right = surfaces[gluing["right"]]["boundary_components"][gluing["right_boundary"]]
        left_word = _based_boundary_word(
            gluing["left"], surfaces[gluing["left"]], left, quotient, primal_tree,
            provenance, decomposition["edge_images"]
        )
        right_word = _based_boundary_word(
            gluing["right"], surfaces[gluing["right"]], right, quotient, primal_tree,
            provenance, decomposition["edge_images"]
        )
        adjusted_right = right_word if degree == 1 else _inverse(right_word)
        if left_word != adjusted_right:
            raise AssertionError(
                f"boundary inclusion mismatch on gluing {index}: "
                f"left={left_word}, adjusted_right={adjusted_right}"
            )
        records.append({
            "gluing": index,
            "left_vertex_space": gluing["left"],
            "right_vertex_space": gluing["right"],
            "map_degree": degree,
            "based_boundary_word_in_cellular_basis": list(left_word),
            "equality_verified_after_tree_cotree_collapse": True,
        })

    return {
        "surface_classification": quotient_result["classification"]["classification"],
        "quotient_counts": {
            "vertices": len(quotient["vertices"]),
            "edges": len(quotient["edges"]),
            "faces": len(quotient["faces"]),
        },
        "cellular_free_rank": len(decomposition["basis_edges"]),
        "gluing_boundary_inclusions": records,
        "all_five_boundary_identifications_verified": len(records) == 5,
        "scope": (
            "the five specified boundary-circle identifications in the AH.386 "
            "four-pants genus-two quotient; based loops are compared in one "
            "tree-cotree cellular basis"
        ),
        "limitation": (
            "this certifies the boundary-subgroup identifications, not yet the "
            "full generator-by-generator isomorphism from the graph-of-spaces "
            "presentation to the quotient-CW presentation"
        ),
    }


if __name__ == "__main__":
    print(verify())
