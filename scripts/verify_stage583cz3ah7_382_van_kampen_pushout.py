#!/usr/bin/env python3
"""AH.7.382: van Kampen pushouts for connected boundary-circle gluings.

This constructs the algebraic pushout presentation from the two cellular
presentations. Boundary inclusions are represented by based loop words using
paths in the chosen spanning trees. It does not solve arbitrary group
isomorphism or the word problem.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7382_381", HERE / "verify_stage583cz3ah7_381_fundamental_group_presentations.py"
)
AH381 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH381)
AH379 = AH381.AH379


def _tree_data(complex_data):
    tree_edges, root = AH381._edge_word(complex_data, None)
    adjacency = {v: [] for v in complex_data["vertices"]}
    for edge, (u, v) in complex_data["edges"].items():
        if edge not in tree_edges:
            continue
        adjacency[u].append((v, edge, 1))
        adjacency[v].append((u, edge, -1))
    parent = {root: None}
    parent_step = {}
    queue = [root]
    for vertex in queue:
        for neighbor, edge, sign in adjacency[vertex]:
            if neighbor not in parent:
                parent[neighbor] = vertex
                parent_step[neighbor] = (edge, sign)
                queue.append(neighbor)
    return tree_edges, root, parent, parent_step


def _path_word(vertex, parent, parent_step):
    steps = []
    current = vertex
    while parent[current] is not None:
        edge, sign = parent_step[current]
        steps.append((edge, sign))
        current = parent[current]
    return list(reversed(steps))


def _multiply(*words):
    return AH381._reduce_word([item for word in words for item in word])


def _inverse(word):
    return [(generator, -exponent) for generator, exponent in reversed(word)]


def _rename_word(word, rename):
    return [(rename[g], exponent) for g, exponent in word]


def based_boundary_words(complex_data, presentation, prefix):
    """Boundary loops transported to the presentation basepoint."""
    _tree, _root, parent, parent_step = _tree_data(complex_data)
    edge_to_generator = {item["edge"]: item["id"] for item in presentation["generators"]}
    result = []
    for component in complex_data.get("boundary_components", []):
        vertices, edges = component["vertices"], component["edges"]
        if len(vertices) != len(edges) or not vertices:
            raise ValueError("boundary component must be a nonempty cyclic edge walk")
        start = vertices[0]
        # The chosen tree path is trivial in the maximal-tree presentation;
        # its conjugation therefore reduces to the identity.
        loop = []
        for i, edge in enumerate(edges):
            u, v = complex_data["edges"][edge]
            tail, head = vertices[i], vertices[(i + 1) % len(vertices)]
            if (u, v) == (tail, head):
                sign = 1
            elif (u, v) == (head, tail):
                sign = -1
            else:
                raise ValueError("boundary edge does not follow its listed cycle")
            if edge in edge_to_generator:
                loop.append((edge_to_generator[edge], sign))
        based = _multiply(path, loop, _inverse(path))
        result.append({
            "word": _rename_word(based, {g: f"{prefix}_{g}" for g in
                                        {item[0] for item in based}}),
            "start_vertex": start,
            "edge_count": len(edges),
        })
    return result


def van_kampen_pushout(left, right, boundary_pairs, boundary_degrees=None):
    """Build <G_L * G_R | i_L(c)=i_R(c)> for paired boundary circles.

    boundary_degrees[k] is the degree (+1 or -1) of the boundary map from
    the chosen oriented left cycle to the chosen oriented right cycle.
    Exactly one connected boundary circle is amalgamated per call.
    """
    if len(boundary_pairs) != 1:
        raise ValueError("van Kampen pushout currently requires exactly one connected boundary-circle intersection")
    if boundary_degrees is None:
        boundary_degrees = [-1]
    if len(boundary_degrees) != 1 or boundary_degrees[0] not in (-1, 1):
        raise ValueError("one boundary map degree (+1 or -1) is required")

    left_presentation = AH381.cellular_fundamental_group(left)
    right_presentation = AH381.cellular_fundamental_group(right)
    li, ri = boundary_pairs[0]
    left_loops = based_boundary_words(left, left_presentation, "L")
    right_loops = based_boundary_words(right, right_presentation, "R")
    if not (0 <= li < len(left_loops) and 0 <= ri < len(right_loops)):
        raise ValueError("boundary component index out of range")

    left_generators = [item["id"] for item in left_presentation["generators"]]
    right_generators = [item["id"] for item in right_presentation["generators"]]
    rename_left = {g: f"L_{g}" for g in left_generators}
    rename_right = {g: f"R_{g}" for g in right_generators}

    generators = [f"L_{g}" for g in left_generators] + [f"R_{g}" for g in right_generators]
    relators = []
    for side, presentation, rename in (
        ("left", left_presentation, rename_left),
        ("right", right_presentation, rename_right),
    ):
        for relator in presentation["relators"]:
            relators.append({
                "source": side,
                "word": _rename_word(relator["word"], rename),
            })

    left_word = left_loops[li]["word"]
    right_word = right_loops[ri]["word"]
    degree = boundary_degrees[0]
    # The map sends the chosen left boundary generator to the degree-th
    # power of the chosen right boundary generator.
    identification = _multiply(
        left_word,
        _inverse(right_word if degree == 1 else _inverse(right_word)),
    )
    relators.append({"source": "boundary_identification", "word": identification})

    return {
        "generators": generators,
        "relators": relators,
        "boundary_identification": {
            "left": left_word,
            "right": right_word,
            "map_degree": degree,
        },
        "theorem": "Seifert-van Kampen pushout / free product with amalgamation",
        "hypotheses": [
            "connected CW operands and a connected boundary-circle intersection",
            "basepoint paths transported along spanning trees",
            "boundary map represented by the supplied degree in the chosen cycle orientations",
            "the pushout presentation is a presentation of the quotient fundamental group",
        ],
        "scope": "one paired boundary circle per pushout; finite polygonal surface CW presentations",
    }


def _abelianized_rank(presentation):
    generators = presentation["generators"]
    columns = len(generators)
    rows = []
    for relator in presentation["relators"]:
        row = [0] * columns
        for generator, exponent in relator["word"]:
            row[generators.index(generator)] += exponent
        rows.append(row)
    rank = AH381._matrix_rank(rows, columns)
    return columns - rank


def verify():
    # Disk + disk along one boundary: both boundary loops are nullhomotopic.
    disk_left = AH379._polygon("dl", 4)
    disk_right = AH379._polygon("dr", 4)
    disk_pushout = van_kampen_pushout(disk_left, disk_right, [(0, 0)], [-1])
    assert _abelianized_rank(disk_pushout) == 0

    # Annulus + disk along one boundary: the annulus core generator is killed.
    annulus = AH379._annulus("an")
    cap = AH379._polygon("cap", 4)
    annulus_disk = van_kampen_pushout(annulus, cap, [(0, 0)], [-1])
    assert _abelianized_rank(annulus_disk) == 0

    # Annulus + annulus along one boundary: Z *_(Z) Z is Z.
    annulus_a = AH379._annulus("aa")
    annulus_b = AH379._annulus("ab")
    annulus_pair = van_kampen_pushout(annulus_a, annulus_b, [(0, 0)], [-1])
    assert _abelianized_rank(annulus_pair) == 1

    # The algebraic pushout uses both operand presentations and an explicit
    # transported boundary relation, not a guessed genus formula.
    return {
        "disk_plus_disk": {
            "generators": len(disk_pushout["generators"]),
            "relators": len(disk_pushout["relators"]),
            "abelianized_rank": _abelianized_rank(disk_pushout),
        },
        "annulus_plus_disk": {
            "generators": len(annulus_disk["generators"]),
            "relators": len(annulus_disk["relators"]),
            "abelianized_rank": _abelianized_rank(annulus_disk),
        },
        "annulus_plus_annulus": {
            "generators": len(annulus_pair["generators"]),
            "relators": len(annulus_pair["relators"]),
            "abelianized_rank": _abelianized_rank(annulus_pair),
        },
        "status": "three one-circle van Kampen pushouts constructed and abelianized",
        "limitation": "abelianized rank is not a general proof of group isomorphism; multiple-component intersections require a graph-of-spaces treatment",
    }


if __name__ == "__main__":
    print(verify())
