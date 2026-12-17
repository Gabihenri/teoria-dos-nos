import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_384_graph_of_spaces_multiple_boundary_gluing.py"
SPEC = importlib.util.spec_from_file_location("ah7384", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
AH379 = M.AH379


def test_two_boundary_annulus_gluing_adds_stable_letter_and_gives_torus():
    result = M.compare_multi_boundary_gluing(
        AH379._annulus("l"), AH379._annulus("r"),
        [(0, 0), (1, 1)], [0, 0], [-1, -1]
    )
    assert result["stable_letters"] == ["t1"]
    assert result["abelianized_rank"] == 2
    assert result["surface_classification"] == {"type": "orientable", "genus": 1}
    assert result["same_reduced_signature"]


def test_single_boundary_case_has_no_stable_letter():
    result = M.compare_multi_boundary_gluing(
        AH379._annulus("l"), AH379._annulus("r"),
        [(0, 0)], [0], [-1]
    )
    assert result["stable_letters"] == []
    assert result["abelianized_rank"] == 1
    assert result["same_reduced_signature"]


def test_duplicate_boundary_pair_is_rejected():
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.graph_of_spaces_presentation(
            AH379._annulus("l"), AH379._annulus("r"),
            [(0, 0), (0, 1)], [-1, -1]
        )


def test_degree_list_length_is_checked():
    with pytest.raises(ValueError, match="one degree is required"):
        M.graph_of_spaces_presentation(
            AH379._annulus("l"), AH379._annulus("r"),
            [(0, 0), (1, 1)], [-1]
        )


def test_invalid_boundary_map_degree_is_rejected():
    with pytest.raises(ValueError, match="degrees must be"):
        M.graph_of_spaces_presentation(
            AH379._annulus("l"), AH379._annulus("r"),
            [(0, 0)], [0]
        )
