#!/usr/bin/env python3
"""AH.7.384: multi-component boundary gluing via a graph-of-spaces presentation.

For two connected vertex spaces joined along k disjoint circles, choose one
circle as a maximal-tree edge. Each additional circle contributes a stable
letter and a conjugacy relation. This is a finite presentation model for the
fundamental groupoid/graph-of-spaces construction in the tested setting.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH381 = _load("verify_stage583cz3ah7_381_fundamental_group_presentations.py", "ah7384_381")
AH382 = _load("verify_stage583cz3ah7_382_van_kampen_pushout.py", "ah7384_382")
AH383 = _load("verify_stage583cz3ah7_383_geometric_algebraic_presentation_comparison.py", "ah7384_383")
AH379 = AH381.AH379


def graph_of_spaces_presentation(left, right, boundary_pairs, boundary_degrees=None):
    """Build a presentation for gluing connected X and Y along k boundary circles.

    The first paired circle is the maximal-tree edge. Every later paired
    circle contributes a stable letter. Degrees describe the map from the
    oriented left boundary loop to the oriented right boundary loop.
    """
    if not boundary_pairs:
        raise ValueError("at least one boundary-circle pair is required")
    if boundary_degrees is None:
        boundary_degrees = [-1] * len(boundary_pairs)
    if len(boundary_degrees) != len(boundary_pairs):
        raise ValueError("one degree is required for each paired boundary circle")
    if any(degree not in (-1, 1) for degree in boundary_degrees):
        raise ValueError("boundary degrees must be +1 or -1")

    left_indices, right_indices = zip(*boundary_pairs)
    if len(set(left_indices)) != len(left_indices) or len(set(right_indices)) != len(right_indices):
        raise ValueError("a boundary component cannot be paired more than once")

    lp = AH381.cellular_fundamental_group(left)
    rp = AH381.cellular_fundamental_group(right)
    left_loops = AH382.based_boundary_words(left, lp, "L")
    right_loops = AH382.based_boundary_words(right, rp, "R")
    for li, ri in boundary_pairs:
        if not (0 <= li < len(left_loops) and 0 <= ri < len(right_loops)):
            raise ValueError("boundary component index out of range")

    left_ids = [item["id"] for item in lp["generators"]]
    right_ids = [item["id"] for item in rp["generators"]]
    rename_l = {g: f"L_{g}" for g in left_ids}
    rename_r = {g: f"R_{g}" for g in right_ids}
    generators = [rename_l[g] for g in left_ids] + [rename_r[g] for g in right_ids]
    relators = []
    for side, presentation, rename in (
        ("left", lp, rename_l), ("right", rp, rename_r)
    ):
        for relator in presentation["relators"]:
            relators.append({
                "source": side,
                "word": AH382._rename_word(relator["word"], rename),
            })

    stable_letters = []
    identifications = []
    for index, ((li, ri), degree) in enumerate(zip(boundary_pairs, boundary_degrees)):
        left_word = left_loops[li]["word"]
        right_word = right_loops[ri]["word"]
        right_image = right_word if degree == 1 else AH382._inverse(right_word)
        if index == 0:
            relation = AH382._multiply(left_word, AH382._inverse(right_image))
            stable = None
        else:
            stable = f"t{index}"
            stable_letters.append(stable)
            generators.append(stable)
            relation = AH382._multiply(
                [(stable, 1)], left_word, [(stable, -1)],
                AH382._inverse(right_image),
            )
        relators.append({
            "source": "boundary_identification",
            "component_pair": [li, ri],
            "stable_letter": stable,
            "word": relation,
        })
        identifications.append({
            "left_boundary": li,
            "right_boundary": ri,
            "degree": degree,
            "stable_letter": stable,
            "left_word": left_word,
            "right_word": right_word,
        })

    return {
        "generators": generators,
        "relators": relators,
        "stable_letters": stable_letters,
        "boundary_identifications": identifications,
        "graph": {
            "vertex_spaces": ["X", "Y"],
            "edge_spaces": len(boundary_pairs),
            "maximal_tree_edge": 0,
            "cycle_rank": len(boundary_pairs) - 1,
        },
        "theorem_scope": (
            "graph-of-spaces presentation for two connected CW vertex spaces "
            "joined by paired connected boundary circles"
        ),
        "limitations": [
            "boundary components are paired injectively and individually",
            "basepoint transports are represented by the maximal-tree presentations",
            "no general groupoid simplifier or isomorphism algorithm is implemented",
        ],
    }


def _abelianized_rank(presentation):
    generators = presentation["generators"]
    rows = []
    for relator in presentation["relators"]:
        row = [0] * len(generators)
        for generator, exponent in relator["word"]:
            row[generators.index(generator)] += exponent
        rows.append(row)
    return len(generators) - AH381._matrix_rank(rows, len(generators))


def compare_multi_boundary_gluing(left, right, boundary_pairs, offsets=None, degrees=None):
    offsets = offsets if offsets is not None else [0] * len(boundary_pairs)
    degrees = degrees if degrees is not None else [-1] * len(boundary_pairs)
    quotient = AH379.quotient_surface_complex(left, right, boundary_pairs, offsets)
    geometric = AH381.cellular_fundamental_group(quotient["complex"])
    algebraic = graph_of_spaces_presentation(left, right, boundary_pairs, degrees)
    geometric_signature = AH383._canonical_signature(geometric)
    algebraic_signature = AH383._canonical_signature(algebraic)
    return {
        "geometric": geometric_signature,
        "graph_of_spaces": algebraic_signature,
        "same_reduced_signature": (
            geometric_signature["generator_count"] == algebraic_signature["generator_count"]
            and geometric_signature["relator_count"] == algebraic_signature["relator_count"]
            and geometric_signature["relators"] == algebraic_signature["relators"]
            and geometric_signature["abelianized_rank"] == algebraic_signature["abelianized_rank"]
        ),
        "abelianized_rank": _abelianized_rank(algebraic),
        "stable_letters": algebraic["stable_letters"],
        "surface_classification": quotient["classification"]["classification"],
        "euler_characteristic": quotient["euler_after_gluing"],
    }


def verify():
    annulus_left = AH379._annulus("ml")
    annulus_right = AH379._annulus("mr")
    result = compare_multi_boundary_gluing(
        annulus_left, annulus_right, [(0, 0), (1, 1)], [0, 0], [-1, -1]
    )
    assert result["abelianized_rank"] == 2, result
    assert len(result["stable_letters"]) == 1
    assert result["surface_classification"] == {"type": "orientable", "genus": 1}
    assert result["euler_characteristic"] == 0
    assert result["same_reduced_signature"], result

    # A single paired circle is the k=1 special case: no stable letter.
    single = compare_multi_boundary_gluing(
        AH379._annulus("sl"), AH379._annulus("sr"), [(0, 0)], [0], [-1]
    )
    assert single["stable_letters"] == []
    assert single["abelianized_rank"] == 1
    assert single["same_reduced_signature"], single

    return {
        "double_annulus_to_torus": result,
        "single_boundary_annulus_gluing": single,
        "status": "graph-of-spaces presentations agree with quotient-CW signatures in both fixtures",
        "scope": "two connected polygonal surfaces joined along one or two disjoint boundary circles",
    }


if __name__ == "__main__":
    print(verify())
