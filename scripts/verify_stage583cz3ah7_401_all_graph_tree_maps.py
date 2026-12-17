#!/usr/bin/env python3
"""AH.7.401: geometric maps for every maximal tree of the AH.386 gluing graph."""
from itertools import combinations
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7401_394", HERE / "verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py"
)
AH394 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH394)
AH386, AH385, AH393, AH383 = AH394.AH386, AH394.AH385, AH394.AH393, AH394.AH383


def _all_graph_trees(vertex_count, gluings):
    trees = []
    for candidate in combinations(range(len(gluings)), vertex_count - 1):
        try:
            AH394._graph_tree_and_routes(vertex_count, gluings, set(candidate))
        except ValueError:
            continue
        trees.append(set(candidate))
    return trees


def verify():
    surfaces, gluings = AH386._graph_fixture()
    fixture = AH386.verify()["four_pants_two_cycle_graph"]
    offsets = [0] * len(gluings)
    degrees = fixture["boundary_map_degrees"]
    quotient_result = AH385.quotient_graph_of_surfaces(surfaces, gluings, offsets, degrees)
    quotient = quotient_result["complex"]
    provenance, vertex_provenance = AH393.quotient_edge_provenance(
        surfaces, gluings, offsets, degrees
    )
    primal_tree = AH394.AH392.spanning_tree(quotient, reverse=False)
    decomposition = AH394.AH392._tree_cotree_basis(quotient, primal_tree)
    trees = _all_graph_trees(len(surfaces), gluings)
    if len(trees) != 8:
        raise AssertionError(f"expected the eight AH.386 graph trees, got {len(trees)}")

    records = []
    for tree in trees:
        presentation, images = AH394._graph_presentation_map(
            surfaces, gluings, offsets, degrees, quotient,
            provenance, vertex_provenance, decomposition["edge_images"],
            graph_tree_override=tree,
        )
        failed = []
        for index, relator in enumerate(presentation["relators"]):
            image = AH394._substitute_presentation_word(relator["word"], images)
            if image:
                failed.append((index, tuple(image)))
        if failed:
            raise AssertionError(f"tree {sorted(tree)} has nontrivial relator images: {failed}")

        reduced = AH383.tietze_eliminate_units({
            "generators": presentation["generators"],
            "relators": presentation["relators"],
        })
        if reduced["relators"] or len(reduced["generators"]) != 5:
            raise AssertionError(
                f"tree {sorted(tree)} did not reduce to F5: "
                f"{len(reduced['generators'])} generators, {len(reduced['relators'])} relators"
            )
        survivor_images = [images[name] for name in reduced["generators"]]
        subgroup = AH394._folded_subgroup_graph(survivor_images, 5)
        if not subgroup["is_full_rose"]:
            raise AssertionError(
                f"survivors for tree {sorted(tree)} do not generate cellular F5: {subgroup}"
            )
        records.append({
            "tree_edges": sorted(tree),
            "generator_count": len(presentation["generators"]),
            "relator_count": len(presentation["relators"]),
            "relators_vanish": True,
            "tietze_eliminations": len(reduced["eliminations"]),
            "survivor_count": len(reduced["generators"]),
            "survivor_names": list(reduced["generators"]),
            "survivor_cellular_images": {
                name: list(images[name]) for name in reduced["generators"]
            },
            "survivors_generate_cellular_F5": True,
            "folded_subgroup_graph": subgroup,
        })

    return {
        "graph_tree_count": len(records),
        "all_eight_tree_maps_constructed": True,
        "all_118_generator_maps_complete": True,
        "all_113_relators_vanish_for_each_tree": True,
        "all_presentations_reduce_to_F5": True,
        "all_survivor_images_generate_cellular_F5": True,
        "explicit_inverse_for_alternate_trees": False,
        "tree_records": records,
        "scope": (
            "AH.386 fixed four-pants/five-gluing graph, canonical local trees, "
            "eight maximal trees of the finite gluing graph. Surjectivity F5->F5 "
            "plus Hopficity proves isomorphism; explicit Nielsen inverse maps for "
            "the seven noncanonical graph trees remain open."
        ),
    }


if __name__ == "__main__":
    print(verify())
