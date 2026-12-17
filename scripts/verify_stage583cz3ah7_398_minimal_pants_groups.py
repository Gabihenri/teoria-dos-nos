#!/usr/bin/env python3
"""AH.7.398: reduce each local pair-of-pants presentation to F2 and transport boundary maps."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7398_386")
AH392 = _load("verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py", "ah7398_392")
AH397 = _load("verify_stage583cz3ah7_397_local_nielsen_transports.py", "ah7398_397")
AH381 = AH386.AH381
AH383 = AH381._load if hasattr(AH381, "_load") else None
# Load the elementary Tietze eliminator used in the repository's presentation audit.
AH383 = _load("verify_stage583cz3ah7_383_geometric_algebraic_presentation_comparison.py", "ah7398_383")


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
        for letter in (mapping[abs(symbol)] if symbol > 0
                       else _inverse(mapping[abs(symbol)]))
    )


def _pair_word(word):
    """Convert AH.381 (generator, exponent) words to signed integer words."""
    return tuple(
        int(generator[1:]) * (1 if exponent > 0 else -1)
        for generator, exponent in word
        for _ in range(abs(exponent))
    )


def _projection(presentation, reduced):
    """Map every original generator to its final Tietze survivor word."""
    original = [item["id"] for item in presentation["generators"]]
    projection = {name: [(name, 1)] for name in original}
    for step in reduced["eliminations"]:
        eliminated = step["generator"]
        replacement = step["replacement"]
        for source, word in list(projection.items()):
            expanded = []
            for generator, exponent in word:
                if generator != eliminated:
                    expanded.append((generator, exponent))
                elif exponent == 1:
                    expanded.extend(replacement)
                else:
                    expanded.extend(AH383._inverse(replacement))
            projection[source] = AH383._reduce(expanded)
    survivors = reduced["generators"]
    survivor_index = {name: i + 1 for i, name in enumerate(survivors)}
    result = {}
    for source, word in projection.items():
        result[source] = _reduce(
            survivor_index[name] * (1 if exponent > 0 else -1)
            for name, exponent in word
            for _ in range(abs(exponent))
        )
    return result, survivor_index


def _edge_change(surface, source_tree, target_tree):
    source_generators, _ = AH397._basis(surface, source_tree)
    target_generators, target_index = AH397._basis(surface, target_tree)
    mapping = {}
    root = min(surface["vertices"], key=repr)
    for i, edge in enumerate(source_generators, 1):
        u, v = surface["edges"][edge]
        loop = AH392._tree_path(surface, source_tree, root, u)
        loop.append((edge, 1))
        loop.extend((e, -sign) for e, sign in reversed(
            AH392._tree_path(surface, source_tree, root, v)
        ))
        mapping[i] = AH397._path_image(loop, target_index)
    if len(source_generators) != len(target_generators):
        raise AssertionError("tree bases have different ranks")
    return mapping


def _presentation_for_tree(surface, tree):
    presentation = AH381.cellular_fundamental_group(surface, tree)
    normalized = {
        "generators": [item["id"] for item in presentation["generators"]],
        "relators": presentation["relators"],
    }
    reduced = AH383.tietze_eliminate_units(normalized)
    if len(reduced["generators"]) != 2 or reduced["relators"]:
        raise AssertionError(
            f"pair-of-pants presentation did not reduce to F2: "
            f"{len(reduced['generators'])} generators, {len(reduced['relators'])} relators"
        )
    projection, survivor_index = _projection(presentation, reduced)
    boundary_words = []
    for item in presentation["boundary_loop_words"]:
        word = _reduce(
            letter
            for generator, exponent in item["word"]
            for letter in (
                projection[generator] if exponent > 0
                else _inverse(projection[generator])
            )
            for _ in range(abs(exponent))
        )
        boundary_words.append(word)
    for relator in presentation["relators"]:
        word = _reduce(
            letter
            for generator, exponent in relator["word"]
            for letter in (
                projection[generator] if exponent > 0
                else _inverse(projection[generator])
            )
            for _ in range(abs(exponent))
        )
        if word:
            raise AssertionError("a face relator did not vanish in the reduced F2 basis")
    return {
        "presentation": presentation,
        "reduced": reduced,
        "projection": projection,
        "survivor_index": survivor_index,
        "boundary_words": boundary_words,
    }


def _transport_minimal_basis(surface, tree_a, tree_b, data_a, data_b):
    edge_map = _edge_change(surface, tree_a, tree_b)
    # A survivor is first expanded into A's 29-edge basis, transported to B,
    # then projected through B's 27 Tietze eliminations into B's F2 basis.
    forward = {}
    inverse = {}
    for survivor_a in data_a["reduced"]["generators"]:
        word_a = data_a["projection"]
        # Invert projection on the two survivor generators by retaining their
        # original edge-loop representatives from the elimination trace.
        pass
    # Construct survivor representatives in original generators by replaying
    # elimination substitutions in the opposite direction.
    def representatives(data):
        reps = {name: ((name, 1),) for name in data["reduced"]["generators"]}
        for step in reversed(data["reduced"]["eliminations"]):
            reps[step["generator"]] = tuple(step["replacement"])
            # Expand every representative through already reconstructed generators.
            for key, word in list(reps.items()):
                expanded = []
                for generator, exponent in word:
                    base = reps.get(generator, ((generator, 1),))
                    expanded.extend(base if exponent > 0 else AH383._inverse(base))
                reps[key] = tuple(AH383._reduce(expanded))
        return reps
    reps_a = representatives(data_a)
    reps_b = representatives(data_b)

    def pair_to_edge_word(word):
        return _reduce(
            int(generator[1:]) * (1 if exponent > 0 else -1)
            for generator, exponent in word
            for _ in range(abs(exponent))
        )
    for i, survivor in enumerate(data_a["reduced"]["generators"], 1):
        word = pair_to_edge_word(reps_a[survivor])
        transported = _substitute(word, edge_map)
        # B's original generators are named g1,...,g29; project into B's F2.
        projected = _reduce(
            letter
            for symbol in transported
            for letter in (
                data_b["projection"][f"g{abs(symbol)}"] if symbol > 0
                else _inverse(data_b["projection"][f"g{abs(symbol)}"])
            )
        )
        forward[i] = projected
    edge_map_back = _edge_change(surface, tree_b, tree_a)
    for i, survivor in enumerate(data_b["reduced"]["generators"], 1):
        word = pair_to_edge_word(reps_b[survivor])
        transported = _substitute(word, edge_map_back)
        projected = _reduce(
            letter
            for symbol in transported
            for letter in (
                data_a["projection"][f"g{abs(symbol)}"] if symbol > 0
                else _inverse(data_a["projection"][f"g{abs(symbol)}"])
            )
        )
        inverse[i] = projected
    return forward, inverse


def _project_edge_word(edge_word, projection):
    return _reduce(
        letter
        for symbol in edge_word
        for letter in (
            projection[f"g{abs(symbol)}"] if symbol > 0
            else _inverse(projection[f"g{abs(symbol)}"])
        )
    )


def _audit_surface(surface, index):
    tree_a = AH392.spanning_tree(surface, reverse=False)
    tree_b = AH392.spanning_tree(surface, reverse=True)
    data_a, data_b = _presentation_for_tree(surface, tree_a), _presentation_for_tree(surface, tree_b)
    if len(data_a["presentation"]["generators"]) != 29 or len(data_a["presentation"]["relators"]) != 27:
        raise AssertionError("unexpected local CW presentation size")
    if len(data_b["presentation"]["generators"]) != 29 or len(data_b["presentation"]["relators"]) != 27:
        raise AssertionError("unexpected alternative local CW presentation size")

    forward, inverse = _transport_minimal_basis(surface, tree_a, tree_b, data_a, data_b)
    for i in (1, 2):
        if _substitute(forward[i], inverse) != (i,):
            raise AssertionError(f"surface {index}: minimal B->A composition fails")
        if _substitute(inverse[i], forward) != (i,):
            raise AssertionError(f"surface {index}: minimal A->B composition fails")

    # Boundary cycles must be based at the same geometric root. Use the
    # canonical tree-A connector for both tree bases, as in AH.397.
    connector_tree = tree_a
    based_boundary_a = []
    based_boundary_b = []
    for component in surface["boundary_components"]:
        walk = AH397._boundary_walk(surface, component)
        start_vertex = component["vertices"][0]
        loop_a = AH397._based_cell_loop(
            surface, tree_a, walk, start_vertex, connector_tree
        )
        loop_b = AH397._based_cell_loop(
            surface, tree_b, walk, start_vertex, connector_tree
        )
        based_boundary_a.append(_project_edge_word(loop_a, data_a["projection"]))
        based_boundary_b.append(_project_edge_word(loop_b, data_b["projection"]))

    boundary_checks = []
    for j, (word_a, word_b) in enumerate(zip(based_boundary_a, based_boundary_b)):
        if _substitute(word_a, forward) != word_b:
            raise AssertionError(f"surface {index}: based boundary component {j} not transported in F2")
        boundary_checks.append(j)

    return {
        "surface": index,
        "original_generators": 29,
        "original_relators": 27,
        "tietze_eliminations": len(data_a["reduced"]["eliminations"]),
        "minimal_generators": len(data_a["reduced"]["generators"]),
        "minimal_relators": len(data_a["reduced"]["relators"]),
        "alternative_tietze_eliminations": len(data_b["reduced"]["eliminations"]),
        "alternative_minimal_generators": len(data_b["reduced"]["generators"]),
        "explicit_minimal_forward_map": {str(k): list(v) for k, v in forward.items()},
        "explicit_minimal_inverse_map": {str(k): list(v) for k, v in inverse.items()},
        "both_compositions_identity": True,
        "boundary_component_count": len(boundary_checks),
        "all_boundary_inclusions_transport_exactly": True,
        "boundary_words_in_F2": [list(word) for word in based_boundary_a],
    }


def verify():
    surfaces, _ = AH386._graph_fixture()
    records = [_audit_surface(surface, i) for i, surface in enumerate(surfaces)]
    return {
        "surface_count": len(records),
        "local_original_generator_counts": [r["original_generators"] for r in records],
        "local_original_relator_counts": [r["original_relators"] for r in records],
        "local_minimal_generator_counts": [r["minimal_generators"] for r in records],
        "local_minimal_relator_counts": [r["minimal_relators"] for r in records],
        "all_minimal_basis_maps_are_mutual_inverses": all(r["both_compositions_identity"] for r in records),
        "all_three_boundary_inclusions_transport_in_F2": all(r["all_boundary_inclusions_transport_exactly"] for r in records),
        "total_boundary_inclusions_checked": sum(r["boundary_component_count"] for r in records),
        "surfaces": records,
        "interpretation": (
            "Each of the four local pair-of-pants presentations reduces by valid "
            "unit Tietze eliminations from 29 generators and 27 relators to F2. "
            "The two tree-dependent minimal bases are related by explicit maps "
            "and inverses; their compositions are identity and all three boundary "
            "inclusions agree after transport in F2."
        ),
        "scope": "four fixed triangulated pair-of-pants complexes in AH.386; two deterministic local trees each",
    }


if __name__ == "__main__":
    print(verify())
