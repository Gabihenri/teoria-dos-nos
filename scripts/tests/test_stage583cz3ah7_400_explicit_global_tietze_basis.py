import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_400_explicit_global_tietze_basis.py"
SPEC = importlib.util.spec_from_file_location("ah7400", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_five_global_relators_are_removed_by_five_unit_tietze_moves():
    result = M.verify()
    assert result["initial_generators"] == 10
    assert result["initial_relators"] == 5
    assert result["tietze_eliminations"] == 5
    assert result["remaining_relators"] == 0
    assert result["all_five_relators_reduce_to_identity"]


def test_survivors_map_to_a_free_basis_of_cellular_F5():
    result = M.verify()
    assert result["surviving_names"] == ["p0_1", "p0_2", "p1_2", "t1", "t2"]
    assert result["survivor_images_in_cellular_F5"] == {
        "1": [1], "2": [2], "3": [3], "4": [-4], "5": [5]
    }


def test_explicit_inverse_maps_are_two_sided():
    result = M.verify()
    assert result["both_compositions_identity"]
    assert result["explicit_inverse_F5_to_survivors"] == {
        "1": [1], "2": [2], "3": [4], "4": [-9], "5": [10]
    }


def test_all_ten_compressed_generator_images_are_recovered():
    result = M.verify()
    assert result["all_ten_original_generator_images_recovered"]
    assert result["global_group"] == "F5"
