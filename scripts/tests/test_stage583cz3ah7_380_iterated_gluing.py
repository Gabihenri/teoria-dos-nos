import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_380_iterated_gluing.py"
SPEC = importlib.util.spec_from_file_location("ah7380", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_two_annuli_glued_along_both_boundaries_form_torus():
    result = M.AH379.quotient_surface_complex(
        M.AH379._annulus("a"), M.AH379._annulus("b"),
        [(0, 0), (1, 1)], [0, 0],
    )
    assert M.topological_signature(result) == {
        "classification": {"type": "orientable", "genus": 1},
        "orientable": True, "boundary_components": 0,
        "euler_characteristic": 0,
    }


def test_three_annulus_chain_is_associative_at_topological_invariant_level():
    result = M.verify()
    left = result["three_annuli_left_associated"]
    right = result["three_annuli_right_associated"]
    assert left == right
    assert left["classification"] == {"type": "orientable", "genus": 0}
    assert left["boundary_components"] == 2


def test_reordering_disjoint_boundary_pairings_preserves_topological_type():
    a, b = M.AH379._annulus("x"), M.AH379._annulus("y")
    first = M.AH379.quotient_surface_complex(a, b, [(0, 0), (1, 1)], [0, 0])
    c, d = M.AH379._annulus("u"), M.AH379._annulus("v")
    second = M.AH379.quotient_surface_complex(c, d, [(1, 1), (0, 0)], [0, 0])
    assert M.topological_signature(first) == M.topological_signature(second)


def test_quotient_boundary_cycles_are_reusable_for_next_gluing():
    ab = M.AH379.quotient_surface_complex(
        M.AH379._annulus("a"), M.AH379._annulus("b"), [(0, 0)]
    )
    assert len(ab["complex"]["boundary_components"]) == 2
    result = M.AH379.quotient_surface_complex(
        ab["complex"], M.AH379._annulus("c"), [(0, 0)]
    )
    assert result["classification"]["counts"]["boundary_components"] == 2


def test_pairing_same_boundary_twice_is_rejected():
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.AH379.quotient_surface_complex(
            M.AH379._annulus("a"), M.AH379._annulus("b"),
            [(0, 0), (0, 1)], [0, 0],
        )
