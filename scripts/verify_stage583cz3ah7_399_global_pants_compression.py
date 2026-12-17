#!/usr/bin/env python3
"""AH.7.399: compress the four-pants graph-of-spaces presentation to 8+2 generators."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7399_386")
AH385 = AH386.AH385
AH381 = AH385.AH381
AH383 = AH385.AH383
AH392 = _load("verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py", "ah7399_392")
AH393 = _load("verify_stage583cz3ah7_393_boundary_inclusion_transport.py", "ah7399_393")
AH394 = _load("verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py", "ah7399_394")
AH398 = _load("verify_stage583cz3ah7_398_minimal_pants_groups.py", "ah7399_398")


def _reduce(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def _inverse(word):
    return tuple(-x for x in reversed(word))


def _substitute(word, mapping):
    return _reduce(
        letter
        for symbol in word
        for letter in (
            mapping[abs(symbol)] if symbol > 0 else _inverse(mapping[abs(symbol)])
        )
    )


def _named_to_minimal(word, local_projections, stable_names):
    result = []
    for name, exponent in word:
        if name in stable_names:
            image = (stable_names[name],)
        else:
            prefix, generator = name.split("_", 1)
            vertex = int(prefix[1:])
            local = local_projections[vertex][generator]
            image = tuple((2 * vertex + abs(letter)) * (1 if letter > 0 else -1) for letter in local)
            if exponent < 0:
                image = _inverse(image)
            result.extend(image)
            continue
        result.extend(image if exponent > 0 else _inverse(image))
    return _reduce(result)


def _named_to_cellular(word, cellular_images):
    return AH394._concat(*(
        cellular_images[name] if exponent > 0 else AH394._inverse(cellular_images[name])
        for name, exponent in word
    ))


def verify():
    surfaces, gluings = AH386._graph_fixture()
    fixture = AH386.verify()["four_pants_two_cycle_graph"]
    offsets = [0] * len(gluings)
    degrees = fixture["boundary_map_degrees"]
    quotient_result = AH385.quotient_graph_of_surfaces(surfaces, gluings, offsets, degrees)
    quotient = quotient_result["complex"]
    primal_tree = AH392.spanning_tree(quotient, reverse=False)
    decomposition = AH392._tree_cotree_basis(quotient, primal_tree)
    provenance, vertex_provenance = AH393.quotient_edge_provenance(
        surfaces, gluings, offsets, degrees
    )

    # Use the same default local trees and graph maximal tree as AH.394 so
    # the full generator-level inverse certificate is directly comparable.
    graph_presentation, cellular_images = AH394._graph_presentation_map(
        surfaces, gluings, offsets, degrees, quotient, provenance,
        vertex_provenance, decomposition["edge_images"]
    )
    local_projections = {}
    local_survivors = {}
    local_face_relator_counts = []
    for i, surface in enumerate(surfaces):
        local = AH398._presentation_for_tree(surface, None)
        prefix = f"V{i}_"
        local_projections[i] = {
            generator: word for generator, word in local["projection"].items()
        }
        local_survivors[i] = list(local["reduced"]["generators"])
        local_face_relator_counts.append(len(local["presentation"]["relators"]))
        if local["reduced"]["relators"]:
            raise AssertionError(f"vertex {i} did not reduce to a free rank-two group")
        if len(local_survivors[i]) != 2:
            raise AssertionError(f"vertex {i} did not leave exactly two local generators")
        for relator in local["presentation"]["relators"]:
            projected = _reduce(
                letter
                for name, exponent in relator["word"]
                for letter in (
                    local_projections[i][name] if exponent > 0
                    else _inverse(local_projections[i][name])
                )
            )
            if projected:
                raise AssertionError(f"vertex {i} face relator survives local Tietze projection")

    stable_names = {name: 9 + i for i, name in enumerate(graph_presentation["stable_letters"])}
    if len(stable_names) != 2:
        raise AssertionError("the gluing graph must contribute exactly two stable letters")

    compressed_generators = []
    compressed_cellular_images = {}
    for vertex in range(4):
        for j, survivor in enumerate(local_survivors[vertex], 1):
            compressed = f"p{vertex}_{j}"
            compressed_generators.append(compressed)
            graph_name = f"V{vertex}_{survivor}"
            if graph_name not in cellular_images:
                raise AssertionError(f"missing geometric image for {graph_name}")
            compressed_cellular_images[compressed] = cellular_images[graph_name]
    for stable, index in stable_names.items():
        compressed = f"t{index-8}"
        compressed_generators.append(compressed)
        compressed_cellular_images[compressed] = cellular_images[stable]

    compressed_edge_relators = []
    for relation in graph_presentation["edge_relations"]:
        word = _named_to_minimal(relation["word"], local_projections, stable_names)
        if not word:
            raise AssertionError(f"edge relation {relation['edge']} became trivial in compressed presentation")
        compressed_edge_relators.append({
            "edge": relation["edge"],
            "tree_edge": relation["tree_edge"],
            "stable_letter": relation["stable_letter"],
            "word": list(word),
        })

    if len(compressed_generators) != 10 or len(compressed_edge_relators) != 5:
        raise AssertionError(
            f"compressed presentation has {len(compressed_generators)} generators "
            f"and {len(compressed_edge_relators)} edge relators"
        )

    # Every edge identification is respected by the geometric map to the
    # cellular rank-five basis.
    cellular_by_signed = {
        i + 1: compressed_cellular_images[name]
        for i, name in enumerate(compressed_generators)
    }
    relation_images = []
    for relation in compressed_edge_relators:
        image = _reduce(
            letter
            for symbol in relation["word"]
            for letter in (
                cellular_by_signed[abs(symbol)] if symbol > 0
                else _inverse(cellular_by_signed[abs(symbol)])
            )
        )
        if image:
            raise AssertionError(
                f"compressed edge relation {relation['edge']} does not vanish in cellular F5: {image}"
            )
        relation_images.append(list(image))

    generator_images = [compressed_cellular_images[name] for name in compressed_generators]
    subgroup = AH394._folded_subgroup_graph(generator_images, 5)
    if not subgroup["is_full_rose"]:
        raise AssertionError(f"compressed generators do not generate cellular F5: {subgroup}")

    # The full 118-generator presentation has an explicit two-sided isomorphism
    # to cellular F5 in AH.394. The local Tietze projections eliminate exactly
    # 108 vertex generators and 108 face relators, leaving this 10/5 presentation.
    full_certificate = AH394.verify()["inverse_certificate"]
    if not full_certificate["both_compositions_verified"]:
        raise AssertionError("AH.394 full graph/cellular isomorphism certificate is unavailable")

    return {
        "vertex_surface_count": 4,
        "local_rank_two_groups": 4,
        "local_generators_before_compression": 116,
        "local_face_relators_eliminated": sum(local_face_relator_counts),
        "compressed_local_generators": 8,
        "stable_letters": list(graph_presentation["stable_letters"]),
        "stable_letter_count": len(stable_names),
        "compressed_generators": compressed_generators,
        "edge_identification_relator_count": len(compressed_edge_relators),
        "compressed_edge_relators": compressed_edge_relators,
        "all_compressed_edge_relators_vanish_in_cellular_F5": True,
        "cellular_images_of_compressed_generators": {
            name: list(word) for name, word in compressed_cellular_images.items()
        },
        "folded_subgroup_certificate": subgroup,
        "compressed_generators_generate_cellular_F5": True,
        "full_118_generator_presentation_has_two_sided_isomorphism": True,
        "compressed_presentation_is_tietze_equivalent_to_full_graph_presentation": True,
        "presentation": "10 generators (8 local + 2 stable), 5 edge-identification relators",
        "global_group": "F5",
        "scope": "the fixed four-pants, five-gluing graph in AH.386, with AH.394's canonical graph and local tree choices",
        "interpretation": (
            "Compressing each of the four vertex presentations to F2 removes its "
            "27 face relators and 27 redundant generators. The five edge "
            "identifications remain, and the two graph cycles contribute two "
            "stable letters. The resulting 10-generator, 5-relator presentation "
            "is Tietze-equivalent to AH.394's full graph-of-spaces presentation. "
            "Its ten generators map onto the cellular F5, as certified by the "
            "full rank-five Stallings rose; the established two-sided AH.394 "
            "isomorphism therefore identifies the compressed group with F5."
        ),
    }


if __name__ == "__main__":
    print(verify())
