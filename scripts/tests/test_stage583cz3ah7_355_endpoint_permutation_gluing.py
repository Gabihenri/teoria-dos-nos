import importlib.util
from pathlib import Path
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_355_endpoint_permutation_gluing.py"
SPEC = importlib.util.spec_from_file_location("ah7355_endpoint_gluing", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def patch():
    return {"strands": {"A": ["A0", "X", "A1"], "B": ["B0", "X", "B1"],
                        "C": ["C0", "C1"]},
            "crossings": {"X": ("A", "B")}, "over": {"X": "A"}}


def test_identity_matching_gives_three_components():
    result = MODULE.compose_boundary(patch(), [("A1","A0"),("B1","B0"),("C1","C0")])
    assert result["component_count"] == 3


def test_transposition_matching_gives_two_components():
    result = MODULE.compose_boundary(patch(), [("A1","B0"),("B1","A0"),("C1","C0")])
    assert result["component_count"] == 2


def test_three_cycle_matching_gives_one_component():
    result = MODULE.compose_boundary(patch(), [("A1","B0"),("B1","C0"),("C1","A0")])
    assert result["component_count"] == 1


def test_rejects_missing_external_endpoint():
    with pytest.raises(ValueError, match="bijectively"):
        MODULE.compose_boundary(patch(), [("A1","A0"),("B1","B0"),("C1","A0")])


def test_rejects_crossing_occurring_on_only_one_strand():
    p = patch()
    p["strands"]["B"] = ["B0", "B1"]
    with pytest.raises(ValueError, match="exactly two"):
        MODULE.validate_patch(p)


def test_rejects_inconsistent_over_under_decoration():
    p = patch()
    p["over"]["X"] = "C"
    with pytest.raises(ValueError, match="incident"):
        MODULE.validate_patch(p)


def test_scope_is_explicit():
    assert "not rotation-system surgery" in MODULE.verify()["scope"]
