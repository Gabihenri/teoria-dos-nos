#!/usr/bin/env python3
"""AH.7.391: reusable Whitehead certificates on earlier graph-of-surfaces fixtures."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH385 = _load("verify_stage583cz3ah7_385_finite_graph_of_surfaces.py", "ah7391_385")
AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7391_386")
AH390 = _load("verify_stage583cz3ah7_390_one_step_whitehead_orbit.py", "ah7391_390")


def _signature_audit(left, right):
    """Compare two canonical presentation signatures without assuming a relator count."""
    if left["generator_count"] != right["generator_count"]:
        return {
            "status": "different_generator_counts",
            "left_generator_count": left["generator_count"],
            "right_generator_count": right["generator_count"],
            "certificate": None,
        }
    if left["relator_count"] != right["relator_count"]:
        return {
            "status": "different_relator_counts",
            "left_relator_count": left["relator_count"],
            "right_relator_count": right["relator_count"],
            "certificate": None,
        }
    if left["relator_count"] == 0:
        return {
            "status": "same_free_group_rank_no_relator_basis_certificate",
            "free_rank": left["generator_count"],
            "certificate": None,
            "scope": "abstract free groups; a concrete Nielsen basis map is not constructed",
        }
    if left["relator_count"] != 1:
        return {
            "status": "multiple_relators_not_yet_supported",
            "relator_count": left["relator_count"],
            "certificate": None,
        }

    left_word = AH390._word(left["relators"][0])
    right_word = AH390._word(right["relators"][0])
    left_rank = max(map(abs, left_word))
    right_rank = max(map(abs, right_word))
    if left_rank != right_rank or len(left_word) != len(right_word):
        return {
            "status": "rank_or_length_mismatch",
            "left_rank": left_rank, "right_rank": right_rank,
            "left_length": len(left_word), "right_length": len(right_word),
            "certificate": None,
        }

    left_ii, left_ii_count = AH390._type_ii_neighbors(left_word)
    right_ii, right_ii_count = AH390._type_ii_neighbors(right_word)
    left_i, left_i_count = AH390._type_i_neighbors(left_word)
    right_i, right_i_count = AH390._type_i_neighbors(right_word)
    left_all = dict(left_ii)
    left_all.update({k: v for k, v in left_i.items() if k not in left_all})
    right_all = dict(right_ii)
    right_all.update({k: v for k, v in right_i.items() if k not in right_all})
    common = sorted(set(left_all) & set(right_all))
    witnesses = [{
        "common_cyclic_class": list(key),
        "left_move": left_all[key],
        "right_move": right_all[key],
    } for key in common]
    for item in witnesses:
        common_class = tuple(item["common_cyclic_class"])
        assert AH390.cyclic_class(item["left_move"]["image_word"]) == common_class
        assert AH390.cyclic_class(item["right_move"]["image_word"]) == common_class
    return {
        "status": "two_move_whitehead_path_found" if common else "no_one_step_intersection_found",
        "rank": left_rank,
        "cyclic_length": len(left_word),
        "type_ii_moves_checked_per_relator": left_ii_count,
        "type_i_signed_permutations_checked_per_relator": left_i_count,
        "left_distinct_classes": len(left_all),
        "right_distinct_classes": len(right_all),
        "common_classes": len(common),
        "witnesses": witnesses,
        "scope": "these two single-relator presentations only",
    }


def verify():
    triangle = AH385.verify()["triangle_cycle"]
    triangle_audit = _signature_audit(triangle["geometric"], triangle["graph_of_spaces"])
    assert triangle["same_reduced_signature"]
    assert triangle_audit["status"] == "two_move_whitehead_path_found", triangle_audit

    pants = AH386.verify()["four_pants_two_cycle_graph"]
    pants_audit = _signature_audit(pants["geometric"], pants["graph_of_spaces"])
    assert pants["same_reduced_signature"]
    assert pants_audit["status"] in (
        "same_free_group_rank_no_relator_basis_certificate",
        "two_move_whitehead_path_found",
    ), pants_audit

    return {
        "three_annuli_triangle_cycle": triangle_audit,
        "four_pants_two_cycle_graph": pants_audit,
        "conclusion": (
            "The triangle-cycle single-relator case has an explicit two-move "
            "Whitehead connection. The pants graph case is classified only "
            "to the extent stated by its signature shape; no Nielsen basis "
            "certificate is claimed for a relator-free free group."
        ),
    }


if __name__ == "__main__":
    print(verify())
