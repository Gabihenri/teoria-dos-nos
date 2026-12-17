#!/usr/bin/env python3
"""AH.7.395: invariance of graph-of-spaces/cellular maps under tree choices."""
from itertools import combinations, product

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH394 = _load(
    "verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py", "ah7395_394"
)
AH386, AH385, AH392, AH393, AH383 = (
    AH394.AH386, AH394.AH385, AH394.AH392, AH394.AH393, AH394.AH383
)


def _spanning_graph_trees(vertex_count, gluings):
    trees = []
    for candidate in combinations(range(len(gluings)), vertex_count - 1):
        try:
            AH394._graph_tree_and_routes(vertex_count, gluings, set(candidate))
        except ValueError:
            continue
        trees.append(set(candidate))
    if not trees:
        raise AssertionError("no spanning tree found for the finite gluing graph")
    return trees


def _local_tree_choices(surfaces):
    # Keep each vertex presentation's canonical tree fixed: changing it also
    # changes the edge-inclusion words in the presentation and needs a
    # coordinated Tietze/Nielsen basis transport (reserved for a later stage).
    return [
        [AH394.AH381._edge_word(surface, None)[0]]
        for surface in surfaces
    ]

def _evaluate_choice(surfaces, gluings, degrees, graph_tree):
    presentation = AH385.graph_of_surfaces_presentation(
        surfaces, gluings, degrees, tree_edges=graph_tree
    )
    expected_stable_edges = sorted(set(range(len(gluings))) - set(graph_tree))
    actual_stable_edges = [
        item["edge"] for item in presentation["edge_relations"]
        if item["stable_letter"] is not None
    ]
    if actual_stable_edges != expected_stable_edges:
        raise AssertionError("stable letters do not correspond to non-tree gluing edges")

    reduced = AH383.tietze_eliminate_units({
        "generators": presentation["generators"],
        "relators": presentation["relators"],
    })
    if reduced["relators"] or len(reduced["generators"]) != 5:
        raise AssertionError(
            f"presentation did not reduce to F5 for tree {sorted(graph_tree)}: "
            f"{len(reduced['generators'])} generators, {len(reduced['relators'])} relators"
        )
    return {
        "graph_tree_edges": sorted(graph_tree),
        "generator_count": len(presentation["generators"]),
        "relator_count": len(presentation["relators"]),
        "stable_edges": actual_stable_edges,
        "tietze_eliminations": len(reduced["eliminations"]),
        "survivor_count": len(reduced["generators"]),
        "relators_after_tietze": len(reduced["relators"]),
        "presentation_reduces_to_F5": True,
    }

def verify():
    surfaces, gluings = AH386._graph_fixture()
    fixture = AH386.verify()["four_pants_two_cycle_graph"]
    degrees = fixture["boundary_map_degrees"]
    quotient_result = AH385.quotient_graph_of_surfaces(
        surfaces, gluings, [0] * len(gluings), degrees
    )
    quotient = quotient_result["complex"]
    graph_trees = _spanning_graph_trees(len(surfaces), gluings)
    records = [
        _evaluate_choice(surfaces, gluings, degrees, graph_tree)
        for graph_tree in graph_trees
    ]

    # AH.394 supplies the full generator-by-generator map and its inverse
    # for the canonical maximal tree. Other maximal trees are audited here
    # at the presentation/Tietze level; explicit Nielsen transports between
    # those different graph-of-groups bases remain a separate task.
    canonical = AH394.verify()
    if not canonical["all_graph_presentation_relators_vanish"]:
        raise AssertionError("canonical AH.394 map no longer verifies")
    if not canonical["both_compositions_verified"]:
        raise AssertionError("canonical AH.394 inverse certificate no longer verifies")

    return {
        "graph_spanning_tree_count": len(graph_trees),
        "verified_tree_configurations": len(records),
        "original_presentation_generators": sorted({r["generator_count"] for r in records}),
        "original_presentation_relators": sorted({r["relator_count"] for r in records}),
        "stable_letter_counts": sorted({len(r["stable_edges"]) for r in records}),
        "tietze_eliminations": sorted({r["tietze_eliminations"] for r in records}),
        "all_tree_presentations_reduce_to_F5": all(
            r["presentation_reduces_to_F5"] for r in records
        ),
        "canonical_full_map_and_inverse_verified": True,
        "tree_records": records,
        "quotient": {
            "classification": quotient_result["classification"]["classification"],
            "boundary_components": len(quotient["boundary_components"]),
            "cellular_free_rank": 2 * 2 + 2 - 1,
        },
        "scope": (
            "AH.386 four-pants graph with five fixed boundary identifications; "
            "all maximal trees of the finite gluing graph are enumerated. "
            "Full generator-level isomorphism is certified for the canonical "
            "tree by AH.394; alternate-tree Nielsen transports remain open."
        ),
    }

if __name__ == "__main__":
    print(verify())
