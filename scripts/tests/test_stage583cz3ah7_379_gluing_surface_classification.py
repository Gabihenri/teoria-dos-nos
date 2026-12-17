import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_379_gluing_surface_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7379", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_two_disks_glued_form_sphere():
    result = M.quotient_surface_complex(M._polygon("l", 4), M._polygon("r", 4), [(0, 0)])
    assert result["classification"]["classification"] == {"type": "orientable", "genus": 0}
    assert result["classification"]["counts"]["boundary_components"] == 0
    assert result["euler_after_gluing"] == 2


def test_annulus_capped_by_disk_remains_disk():
    result = M.quotient_surface_complex(M._annulus("a"), M._polygon("d", 4), [(0, 0)], [2])
    assert result["classification"]["classification"] == {"type": "orientable", "genus": 0}
    assert result["classification"]["counts"]["boundary_components"] == 1
    assert result["euler_after_gluing"] == 1


def test_two_annuli_glued_along_one_boundary_form_annulus():
    result = M.quotient_surface_complex(M._annulus("x"), M._annulus("y"), [(0, 0)])
    assert result["classification"]["classification"] == {"type": "orientable", "genus": 0}
    assert result["classification"]["counts"]["boundary_components"] == 2
    assert result["euler_after_gluing"] == 0


def test_common_refinement_handles_different_boundary_subdivisions():
    left, right = M._polygon("tri", 3), M._polygon("sq", 4)
    result = M.quotient_surface_complex(left, right, [(0, 0)])
    assert result["refinement"][0]["common_subdivision"] == 12
    assert result["classification"]["counts"]["euler_characteristic"] == 2
    assert result["classification"]["counts"]["boundary_components"] == 0


def test_invalid_boundary_pair_is_rejected():
    with pytest.raises(ValueError, match="boundary component index out of range"):
        M.quotient_surface_complex(M._polygon("a", 4), M._polygon("b", 4), [(1, 0)])


def test_repeated_boundary_pair_is_rejected():
    a, b = M._annulus("a"), M._annulus("b")
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.quotient_surface_complex(a, b, [(0, 0), (0, 1)])


def test_non_surface_input_is_rejected_by_classifier():
    invalid = M._polygon("p", 4)
    invalid["faces"] = []
    with pytest.raises(ValueError, match="must contain faces"):
        M.quotient_surface_complex(invalid, M._polygon("q", 4), [(0, 0)])
