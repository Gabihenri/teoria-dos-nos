#!/usr/bin/env python3
"""AH.7.394: map the full graph-of-spaces presentation to the cellular free basis."""
import importlib.util
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7394_386")
AH385 = AH386.AH385
AH381 = AH385.AH381
AH383 = AH385.AH383
AH392 = _load("verify_stage583cz3ah7_392_spanning_tree_nielsen_basis.py", "ah7394_392")
AH393 = _load("verify_stage583cz3ah7_393_boundary_inclusion_transport.py", "ah7394_393")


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


def _concat(*words):
    return _reduce(letter for word in words for letter in word)


def _tagged_inverse(walk):
    return [(vertex, edge, -sign) for vertex, edge, sign in reversed(walk)]


def _local_tree_path(surface, start, finish, tree=None):
    if tree is None:
        tree, _ = AH381._edge_word(surface, None)
    return AH392._tree_path(surface, tree, start, finish)


def _graph_tree_and_routes(vertex_count, gluings, tree_override=None):
    if tree_override is None:
        allowed = set(range(len(gluings)))
    else:
        allowed = set(tree_override)
        if len(allowed) != vertex_count - 1 or any(
            not isinstance(i, int) or i < 0 or i >= len(gluings) for i in allowed
        ):
            raise ValueError("graph tree override must contain V-1 valid gluing indices")
    adjacency = [[] for _ in range(vertex_count)]
    for index in sorted(allowed):
        edge = gluings[index]
        u, v = edge["left"], edge["right"]
        adjacency[u].append((v, index))
        adjacency[v].append((u, index))
    parent = {0: None}
    parent_edge = {}
    queue = deque([0])
    tree = set()
    while queue:
        u = queue.popleft()
        for v, edge_index in adjacency[u]:
            if v not in parent:
                parent[v] = u
                parent_edge[v] = edge_index
                tree.add(edge_index)
                queue.append(v)
    if len(parent) != vertex_count:
        raise ValueError("underlying graph must be connected")
    if tree_override is not None and tree != allowed:
        raise ValueError("graph tree override contains a cycle or is disconnected")
    return tree, parent, parent_edge

def _graph_route(target, parent, parent_edge):
    route = []
    current = target
    while parent[current] is not None:
        route.append((parent[current], current, parent_edge[current]))
        current = parent[current]
    return list(reversed(route))


def _mapped_boundary_vertex(gluing, from_vertex, surfaces, offset, degree):
    left, right = gluing["left"], gluing["right"]
    lc = surfaces[left]["boundary_components"][gluing["left_boundary"]]
    rc = surfaces[right]["boundary_components"][gluing["right_boundary"]]
    n = len(lc["vertices"])
    if len(rc["vertices"]) != n:
        raise ValueError("paired boundary subdivisions differ")
    if from_vertex == left:
        j = 0
        target = (offset + j) % n if degree == 1 else (offset - j) % n
        return rc["vertices"][target]
    if from_vertex == right:
        target_index = 0
        j = (target_index - offset) % n if degree == 1 else (offset - target_index) % n
        return lc["vertices"][j]
    raise ValueError("vertex space is not incident to gluing")


def _path_to_surface_vertex(target_space, target_vertex, surfaces, gluings,
                            offsets, degrees, graph_routes, local_trees=None):
    """Lift a graph-tree route to tagged 1-skeleton paths in the vertex surfaces."""
    route = _graph_route(target_space, graph_routes[0], graph_routes[1])
    start_root = min(surfaces[0]["vertices"], key=repr)
    current_space = 0
    entry_vertex = start_root
    walk = []
    for u, v, edge_index in route:
        if current_space != u:
            raise AssertionError("graph route lost its current vertex space")
        gluing = gluings[edge_index]
        if u == gluing["left"]:
            component = surfaces[u]["boundary_components"][gluing["left_boundary"]]
        else:
            component = surfaces[u]["boundary_components"][gluing["right_boundary"]]
        exit_vertex = component["vertices"][0]
        local_path = _local_tree_path(surfaces[u], entry_vertex, exit_vertex, None if local_trees is None else local_trees[u])
        walk.extend((u, edge, sign) for edge, sign in local_path)
        mapped_vertex = _mapped_boundary_vertex(
            gluing, u, surfaces, offsets[edge_index], degrees[edge_index]
        )
        entry_vertex = mapped_vertex
        current_space = v
    if current_space != target_space:
        raise AssertionError("graph route ended in wrong vertex space")
    local_path = _local_tree_path(surfaces[target_space], entry_vertex, target_vertex, None if local_trees is None else local_trees[target_space])
    walk.extend((target_space, edge, sign) for edge, sign in local_path)
    return walk


def _word_of_tagged_walk(walk, provenance, edge_images):
    return AH393._translate_tagged_walk(walk, provenance, edge_images)


def _graph_presentation_map(surfaces, gluings, offsets, degrees, quotient,
                            provenance, vertex_provenance, edge_images,
                            graph_tree_override=None, local_trees=None):
    graph_tree, parent, parent_edge = _graph_tree_and_routes(
        len(surfaces), gluings, graph_tree_override
    )
    routes = (parent, parent_edge)
    basepoint = min(surfaces[0]["vertices"], key=repr)
    presentation = AH385.graph_of_surfaces_presentation(
        surfaces, gluings, degrees, tree_edges=graph_tree, local_trees=local_trees
    )
    images = {}

    for vertex_index, surface in enumerate(surfaces):
        local_presentation = AH381.cellular_fundamental_group(
            surface, None if local_trees is None else local_trees[vertex_index]
        )
        local_root = local_presentation["basepoint"]
        connector = _path_to_surface_vertex(
            vertex_index, local_root, surfaces, gluings, offsets, degrees, routes, local_trees
        )
        local_tree = (None if local_trees is None else local_trees[vertex_index])
        if local_tree is None:
            local_tree, _ = AH381._edge_word(surface, None)
        for generator in local_presentation["generators"]:
            edge = generator["edge"]
            u, v = surface["edges"][edge]
            loop = _local_tree_path(surface, local_root, u, local_tree)
            loop.append((edge, 1))
            loop.extend((e, -sign) for e, sign in reversed(
                _local_tree_path(surface, local_root, v, local_tree)
            ))
            tagged_loop = [(vertex_index, e, sign) for e, sign in loop]
            based_loop = connector + tagged_loop + _tagged_inverse(connector)
            name = f"V{vertex_index}_{generator['id']}"
            images[name] = _word_of_tagged_walk(based_loop, provenance, edge_images)

    for edge_index, gluing in enumerate(gluings):
        if edge_index in graph_tree:
            continue
        left, right = gluing["left"], gluing["right"]
        left_component = surfaces[left]["boundary_components"][gluing["left_boundary"]]
        left_start = left_component["vertices"][0]
        right_start = _mapped_boundary_vertex(
            gluing, left, surfaces, offsets[edge_index], degrees[edge_index]
        )
        p_left = _path_to_surface_vertex(
            left, left_start, surfaces, gluings, offsets, degrees, routes, local_trees
        )
        p_right = _path_to_surface_vertex(
            right, right_start, surfaces, gluings, offsets, degrees, routes, local_trees
        )
        # Convention in AH.385: t * left_boundary * t^-1 = right_boundary.
        stable_loop = p_right + _tagged_inverse(p_left)
        name = f"t{len([e for e in range(edge_index + 1) if e not in graph_tree])}"
        images[name] = _word_of_tagged_walk(stable_loop, provenance, edge_images)

    if set(images) != set(presentation["generators"]):
        raise AssertionError(
            f"generator map incomplete: missing={set(presentation['generators'])-set(images)}, "
            f"extra={set(images)-set(presentation['generators'])}"
        )
    return presentation, images


def _substitute_presentation_word(word, images):
    return _concat(*(images[name] if exponent == 1 else _inverse(images[name])
                     for name, exponent in word))


def _folded_subgroup_graph(words, rank):
    """Fold a bouquet of labelled loops and return its core graph rank and size."""
    edges = []
    next_vertex = 1
    for word in words:
        current = 0
        for index, letter in enumerate(word):
            target = 0 if index == len(word) - 1 else next_vertex
            if target != 0:
                next_vertex += 1
            edges.append((current, letter, target))
            edges.append((target, -letter, current))
            current = target
    parent = list(range(next_vertex))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    changed = True
    while changed:
        changed = False
        outgoing = {}
        for source, label, target in edges:
            key = (find(source), label)
            endpoint = find(target)
            if key in outgoing:
                old = find(outgoing[key])
                if old != endpoint:
                    parent[old] = endpoint
                    changed = True
            else:
                outgoing[key] = endpoint

    vertices = {find(i) for i in range(next_vertex)}
    undirected = set()
    for source, label, target in edges:
        source, target = find(source), find(target)
        if label > 0:
            undirected.add((source, label, target))
        else:
            undirected.add((target, -label, source))
    edge_count = len(undirected)
    graph_rank = edge_count - len(vertices) + 1
    missing_labels = sorted(
        label for label in range(1, rank + 1)
        if (find(0), label, find(0)) not in undirected
    ) if len(vertices) == 1 else list(range(1, rank + 1))
    return {
        "vertices": len(vertices),
        "edges": edge_count,
        "rank": graph_rank,
        "is_full_rose": len(vertices) == 1 and graph_rank == rank and not missing_labels,
        "missing_positive_labels": missing_labels,
    }



def _reduce_named(word):
    out = []
    for name, exponent in word:
        if out and out[-1][0] == name:
            total = out[-1][1] + exponent
            out.pop()
            if total:
                out.append((name, total))
        elif exponent:
            out.append((name, exponent))
    return out


def _inverse_named(word):
    return [(name, -exponent) for name, exponent in reversed(word)]


def _substitute_named(word, mapping):
    return _reduce_named(
        item
        for name, exponent in word
        for item in (mapping[name] if exponent == 1 else _inverse_named(mapping[name]))
    )


def _expand_tietze_eliminations(original_generators, reduced):
    """Express every original presentation generator in the final survivors."""
    expressions = {name: [(name, 1)] for name in reduced["generators"]}
    for step in reversed(reduced["eliminations"]):
        expressions[step["generator"]] = _substitute_named(
            step["replacement"], expressions
        )
    if set(expressions) != set(original_generators):
        raise AssertionError("Tietze expansion did not recover every original generator")
    return expressions


def _two_sided_isomorphism_certificate(original_generators, images, reduced):
    survivors = reduced["generators"]
    survivor_images = {name: images[name] for name in survivors}
    expected = {
        survivors[0]: (2,),
        survivors[1]: (-4, 3, 4),
        survivors[2]: (5, 3, -1, -5),
        survivors[3]: (-4,),
        survivors[4]: (5,),
    }
    if survivor_images != expected:
        raise AssertionError(
            f"unexpected survivor images; update the explicit inverse derivation: {survivor_images}"
        )

    # Let A,B,C,D,E denote the five surviving algebraic generators. Their
    # cellular images are x2, x4^-1 x3 x4, x5 x3 x1^-1 x5^-1, x4^-1, x5.
    # Solving these equations gives the inverse basis map below.
    cellular_to_survivors = {
        1: [(survivors[4], -1), (survivors[2], -1), (survivors[4], 1),
            (survivors[3], -1), (survivors[1], 1), (survivors[3], 1)],
        2: [(survivors[0], 1)],
        3: [(survivors[3], -1), (survivors[1], 1), (survivors[3], 1)],
        4: [(survivors[3], -1)],
        5: [(survivors[4], 1)],
    }

    def map_survivor_word_to_cellular(word):
        return _concat(*(
            survivor_images[name] if exponent == 1 else _inverse(survivor_images[name])
            for name, exponent in word
        ))

    for generator in range(1, 6):
        image = map_survivor_word_to_cellular(cellular_to_survivors[generator])
        if image != (generator,):
            raise AssertionError(
                f"cellular-to-algebraic inverse failed on x{generator}: {image}"
            )

    expansions = _expand_tietze_eliminations(original_generators, reduced)
    def map_cellular_word_to_survivors(word):
        return _reduce_named(
            item
            for letter in word
            for item in (
                cellular_to_survivors[abs(letter)]
                if letter > 0
                else _inverse_named(cellular_to_survivors[abs(letter)])
            )
        )

    for name in original_generators:
        expanded_image = map_survivor_word_to_cellular(expansions[name])
        if expanded_image != images[name]:
            raise AssertionError(
                f"Tietze expansion and geometric image disagree for {name}: "
                f"{expanded_image} != {images[name]}"
            )
        reverse_composite = map_cellular_word_to_survivors(images[name])
        if reverse_composite != expansions[name]:
            raise AssertionError(
                f"reverse composition disagrees with Tietze certificate for {name}: "
                f"{reverse_composite} != {expansions[name]}"
            )

    # The reverse composite sends each original algebraic generator to the
    # same word in the five survivors as the explicit Tietze elimination trace.
    reverse_composition = {
        name: [[g, exponent] for g, exponent in expansions[name]]
        for name in original_generators
    }
    return {
        "cellular_basis_to_surviving_graph_generators": {
            f"x{index}": [[name, exponent] for name, exponent in word]
            for index, word in cellular_to_survivors.items()
        },
        "original_graph_generators_as_survivors": reverse_composition,
        "cellular_to_graph_then_graph_to_cellular_is_identity": True,
        "graph_to_cellular_then_cellular_to_graph_matches_all_118_generators": True,
        "both_compositions_verified": True,
    }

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
    graph_presentation, images = _graph_presentation_map(
        surfaces, gluings, offsets, degrees, quotient, provenance,
        vertex_provenance, decomposition["edge_images"]
    )

    failed_relators = []
    for index, relator in enumerate(graph_presentation["relators"]):
        image = _substitute_presentation_word(relator["word"], images)
        if image:
            failed_relators.append({
                "index": index,
                "source": relator.get("source"),
                "word": relator["word"],
                "image_in_cellular_basis": list(image),
            })
    if failed_relators:
        raise AssertionError(f"graph presentation relators do not vanish: {failed_relators}")

    reduced = AH383.tietze_eliminate_units({
        "generators": graph_presentation["generators"],
        "relators": graph_presentation["relators"],
    })
    if reduced["relators"] or len(reduced["generators"]) != 5:
        raise AssertionError(
            f"AH.386 graph presentation did not reduce to F5: "
            f"generators={len(reduced['generators'])}, relators={len(reduced['relators'])}"
        )
    survivor_images = [images[name] for name in reduced["generators"]]
    subgroup = _folded_subgroup_graph(survivor_images, 5)
    if not subgroup["is_full_rose"]:
        raise AssertionError(f"surviving graph generators do not generate cellular F5: {subgroup}")
    inverse_certificate = _two_sided_isomorphism_certificate(
        graph_presentation["generators"], images, reduced
    )

    return {
        "quotient_surface": quotient_result["classification"]["classification"],
        "quotient_counts": {
            "vertices": len(quotient["vertices"]),
            "edges": len(quotient["edges"]),
            "faces": len(quotient["faces"]),
            "boundary_components": len(quotient["boundary_components"]),
        },
        "cellular_basis_rank": len(decomposition["basis_edges"]),
        "graph_presentation_generator_count": len(graph_presentation["generators"]),
        "graph_presentation_relator_count": len(graph_presentation["relators"]),
        "vertex_and_stable_generator_images": {
            name: list(word) for name, word in images.items()
        },
        "all_graph_presentation_relators_vanish": True,
        "tietze_survivors": reduced["generators"],
        "tietze_elimination_count": len(reduced["eliminations"]),
        "survivor_image_subgroup_graph": subgroup,
        "survivor_images_generate_cellular_free_group": True,
        "inverse_certificate": inverse_certificate,
        "both_compositions_verified": inverse_certificate["both_compositions_verified"],
        "isomorphism_argument": (
            "The graph-of-spaces presentation reduces by explicit unit Tietze "
            "eliminations to F5. Its five surviving generators map to a generating "
            "five-tuple of the cellular F5, certified by a folded Stallings core "
            "graph equal to the rank-five rose. Thus the induced epimorphism F5->F5 "
            "is an isomorphism (finitely generated free groups are Hopfian)."
        ),
        "scope": "the AH.386 four-pants graph with five specified boundary gluings",
    }


if __name__ == "__main__":
    print(verify())
