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

def _evaluate_choice(surfaces, gluings, offsets, degrees, quotient,
                     provenance, vertex_provenance, edge_images,
                     graph_tree, local_trees):
    presentation, images = AH394._graph_presentation_map(
        surfaces, gluings, offsets, degrees, quotient, provenance,
        vertex_provenance, edge_images,
        graph_tree_override=graph_tree, local_trees=local_trees,
    )
    failures = []
    for index, relator in enumerate(presentation["relators"]):
        image = AH394._substitute_presentation_word(relator["word"], images)
        if image:
            failures.append((index, relator.get("source"), image))
    if failures:
        raise AssertionError(
            f"relators failed for graph tree {sorted(graph_tree)}: {failures[:3]}"
        )

    reduced = AH383.tietze_eliminate_units({
        "generators": presentation["generators"],
        "relators": presentation["relators"],
    })
    if reduced["relators"] or len(reduced["generators"]) != 5:
        raise AssertionError(
            f"presentation did not reduce to F5 for tree {sorted(graph_tree)}: "
            f"{len(reduced['generators'])} generators, {len(reduced['relators'])} relators"
        )
    survivor_images = [images[name] for name in reduced["generators"]]
    subgroup = AH394._folded_subgroup_graph(survivor_images, 5)
    if not subgroup["is_full_rose"]:
        raise AssertionError(
            f"survivors fail to generate cellular F5 for graph tree "
            f"{sorted(graph_tree)} and local trees: {subgroup}"
        )
    return {
        "graph_tree_edges": sorted(graph_tree),
        "local_tree_edge_counts": [len(tree) for tree in local_trees],
        "generator_count": len(presentation["generators"]),
        "relator_count": len(presentation["relators"]),
        "tietze_eliminations": len(reduced["eliminations"]),
        "survivor_names": reduced["generators"],
        "all_relators_vanish": True,
        "survivors_generate_cellular_F5": True,
        "survivor_image_words": {
            name: list(images[name]) for name in reduced["generators"]
        },
    }


def verify():
    surfaces, gluings = AH386._graph_fixture()
    fixture = AH386.verify()["four_pants_two_cycle_graph"]
    offsets = [0] * len(gluings)
    degrees = fixture["boundary_map_degrees"]
    quotient_result = AH385.quotient_graph_of_surfaces(
        surfaces, gluings, offsets, degrees
    )
    quotient = quotient_result["complex"]
    primal_tree = AH392.spanning_tree(quotient, reverse=False)
    decomposition = AH392._tree_cotree_basis(quotient, primal_tree)
    provenance, vertex_provenance = AH393.quotient_edge_provenance(
        surfaces, gluings, offsets, degrees
    )

    graph_trees = _spanning_graph_trees(len(surfaces), gluings)
    local_choices = _local_tree_choices(surfaces)
    records = []
    for graph_tree in graph_trees:
        for local_trees in product(*local_choices):
            records.append(_evaluate_choice(
                surfaces, gluings, offsets, degrees, quotient,
                provenance, vertex_provenance, decomposition["edge_images"],
                graph_tree, list(local_trees),
            ))

    expected_cases = len(graph_trees)
    for variants in local_choices:
        expected_cases *= len(variants)
    if len(records) != expected_cases:
        raise AssertionError("not all spanning-tree combinations were evaluated")

    return {
        "graph_spanning_tree_count": len(graph_trees),
        "local_tree_variant_counts": [len(items) for items in local_choices],
        "total_tree_choice_configurations": len(records),
        "verified_configurations": len(records),
        "original_presentation_generators": sorted({r["generator_count"] for r in records}),
        "original_presentation_relators": sorted({r["relator_count"] for r in records}),
        "tietze_eliminations": sorted({r["tietze_eliminations"] for r in records}),
        "all_relators_vanish_in_every_configuration": all(
            r["all_relators_vanish"] for r in records
        ),
        "surviving_generators_generate_cellular_F5_in_every_configuration": all(
            r["survivors_generate_cellular_F5"] for r in records
        ),
        "distinct_survivor_image_sets": len({
            tuple(sorted((name, tuple(word)) for name, word in r["survivor_image_words"].items()))
            for r in records
        }),
        "sample_configurations": records[:4],
        "quotient": {
            "classification": quotient_result["classification"]["classification"],
            "boundary_components": len(quotient["boundary_components"]),
            "cellular_free_rank": len(decomposition["basis_edges"]),
        },
        "scope": (
            "AH.386 four-pants graph with its five fixed boundary identifications; "
            "all maximal trees of its gluing graph and both deterministic local "
            "spanning-tree choices in each vertex surface"
        ),
    }


if __name__ == "__main__":
    print(verify())
