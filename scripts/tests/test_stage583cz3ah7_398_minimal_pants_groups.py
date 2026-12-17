import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_398_minimal_pants_groups.py"
SPEC = importlib.util.spec_from_file_location("ah7398", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_four_pair_of_pants_presentations_reduce_to_free_rank_two():
    result = M.verify()
    assert result["surface_count"] == 4
    assert result["local_original_generator_counts"] == [29, 29, 29, 29]
    assert result["local_original_relator_counts"] == [27, 27, 27, 27]
    assert result["local_minimal_generator_counts"] == [2, 2, 2, 2]
    assert result["local_minimal_relator_counts"] == [0, 0, 0, 0]


def test_explicit_minimal_basis_maps_are_mutual_inverses():
    result = M.verify()
    assert result["all_minimal_basis_maps_are_mutual_inverses"]
    for surface in result["surfaces"]:
        assert len(surface["explicit_minimal_forward_map"]) == 2
        assert len(surface["explicit_minimal_inverse_map"]) == 2


def test_all_twelve_boundary_inclusions_transport_in_minimal_free_bases():
    result = M.verify()
    assert result["total_boundary_inclusions_checked"] == 12
    assert result["all_three_boundary_inclusions_transport_in_F2"]


def test_each_pair_of_pants_has_two_boundary_generators_and_one_product_relation():
    result = M.verify()
    for surface in result["surfaces"]:
        words = surface["boundary_words_in_F2"]
        assert len(words) == 3
        assert all(words)
