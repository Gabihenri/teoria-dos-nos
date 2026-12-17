#!/usr/bin/env python3
"""AH.7.396: transport vertex-space spanning-tree changes through graph gluings."""
from itertools import product
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH394 = _load(
    "verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py", "ah7396_394"
)
AH386, AH385, AH381, AH392, AH393, AH383 = (
    AH394.AH386, AH394.AH385, AH394.AH381,
    AH394.AH392, AH394.AH393, AH394.AH383,
)


def _local_tree_variants(surfaces):
    variants = []
    for index, surface in enumerate(surfaces):
        forward = AH392.spanning_tree(surface, reverse=False)
        reverse = AH392.spanning_tree(surface, reverse=True)
        if forward == reverse:
            raise AssertionError(
                f"vertex surface {index} did not produce two distinct deterministic trees"
            )
        variants.append((forward, reverse))
    return variants


def _evaluate(surfaces, gluings, offsets, degrees, quotient, provenance,
              vertex_provenance, edge_images, local_trees):
    presentation, images = AH394._graph_presentation_map(
        surfaces, gluings, offsets, degrees, quotient, provenance,
        vertex_provenance, edge_images, local_trees=list(local_trees),
    )

    failed = []
    edge_relation_results = []
    for index, relator in enumerate(presentation["relators"]):
        image = AH394._substitute_presentation_word(relator["word"], images)
        if image:
            failed.append({
                "index": index, "source": relator.get("source"),
                "edge": relator.get("edge"), "image": list(image),
            })
        if relator.get("source") == "edge_identification":
            edge_relation_results.append({
                "edge": relator["edge"], "maps_to_identity": not image,
            })
    if failed:
        raise AssertionError(f"relators fail under local-tree transport: {failed[:5]}")
    if len(edge_relation_results) != len(gluings) or not all(
        item["maps_to_identity"] for item in edge_relation_results
    ):
        raise AssertionError("not all five boundary-identification relations vanish")

    reduced = AH383.tietze_eliminate_units({
        "generators": presentation["generators"],
        "relators": presentation["relators"],
    })
    if reduced["relators"] or len(reduced["generators"]) != 5:
        raise AssertionError(
            f"presentation did not reduce to F5: "
            f"{len(reduced['generators'])} generators, {len(reduced['relators'])} relators"
        )
    survivor_images = [images[name] for name in reduced["generators"]]
    subgroup = AH394._folded_subgroup_graph(survivor_images, 5)
    if not subgroup["is_full_rose"]:
        raise AssertionError(f"survivor images do not generate cellular F5: {subgroup}")

    local_generator_counts = []
    local_boundary_words = []
    for index, (surface, tree) in enumerate(zip(surfaces, local_trees)):
        local = AH381.cellular_fundamental_group(surface, tree)
        local_generator_counts.append(len(local["generators"]))
        local_boundary_words.append({
            "vertex": index,
            "boundary_count": len(local["boundary_loop_words"]),
            "boundary_word_lengths": [
                len(item["word"]) for item in local["boundary_loop_words"]
            ],
        })

    return {
        "local_tree_edge_counts": [len(tree) for tree in local_trees],
        "local_generator_counts": local_generator_counts,
        "presentation_generators": len(presentation["generators"]),
        "presentation_relators": len(presentation["relators"]),
        "tietze_eliminations": len(reduced["eliminations"]),
        "survivors": reduced["generators"],
        "survivor_images_generate_cellular_F5": True,
        "all_relators_vanish": True,
        "boundary_identification_relations": edge_relation_results,
        "local_boundary_word_data": local_boundary_words,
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
    choices = _local_tree_variants(surfaces)
    records = [
        _evaluate(
            surfaces, gluings, offsets, degrees, quotient, provenance,
            vertex_provenance, decomposition["edge_images"], selected,
        )
        for selected in product(*choices)
    ]
    expected = 1
    for pair in choices:
        expected *= len(pair)
    if len(records) != expected:
        raise AssertionError("not all local spanning-tree combinations were evaluated")

    return {
        "vertex_surface_count": len(surfaces),
        "local_tree_variant_counts": [len(pair) for pair in choices],
        "total_local_tree_configurations": len(records),
        "verified_configurations": len(records),
        "presentation_generator_counts": sorted({
            item["presentation_generators"] for item in records
        }),
        "presentation_relator_counts": sorted({
            item["presentation_relators"] for item in records
        }),
        "tietze_elimination_counts": sorted({
            item["tietze_eliminations"] for item in records
        }),
        "all_relators_vanish_in_every_configuration": all(
            item["all_relators_vanish"] for item in records
        ),
        "all_five_boundary_identifications_vanish_in_every_configuration": all(
            len(item["boundary_identification_relations"]) == 5
            and all(rel["maps_to_identity"] for rel in item["boundary_identification_relations"])
            for item in records
        ),
        "survivor_images_generate_cellular_F5_in_every_configuration": all(
            item["survivor_images_generate_cellular_F5"] for item in records
        ),
        "distinct_survivor_image_sets": len({
            tuple(sorted((name, tuple(word)) for name, word in item["survivor_image_words"].items()))
            for item in records
        }),
        "sample_configurations": records[:4],
        "quotient": {
            "classification": quotient_result["classification"]["classification"],
            "boundary_components": len(quotient["boundary_components"]),
            "cellular_free_rank": len(decomposition["basis_edges"]),
        },
        "interpretation": (
            "For each of the 2^4 local spanning-tree choices, the graph-of-spaces "
            "presentation maps all its relators, including all five boundary "
            "identifications, to the identity in the cellular free group. After "
            "unit Tietze elimination, five surviving generators map onto the "
            "rank-five cellular free group (folded core is the full rose). The "
            "induced F5-to-F5 epimorphism is an isomorphism by Hopficity. An "
            "explicit inverse Nielsen word map for every noncanonical local-tree "
            "configuration is not constructed here."
        ),
        "scope": (
            "AH.386 four-pants graph, five fixed boundary identifications, "
            "canonical graph maximal tree, and both deterministic local "
            "spanning trees in each of the four vertex surfaces"
        ),
    }


if __name__ == "__main__":
    print(verify())
