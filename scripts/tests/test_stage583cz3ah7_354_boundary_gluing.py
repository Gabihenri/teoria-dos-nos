import importlib.util
from pathlib import Path
import pytest

BASE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ah7354_gluing", BASE / "verify_stage583cz3ah7_354_boundary_gluing.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_gluing_preserves_two_closed_components():
    result = MODULE.verify()
    assert result["before"]["component_count"] == result["after_r2"]["component_count"] == 2


def test_gluing_adds_exactly_two_crossings():
    result = MODULE.verify()
    assert result["before"]["crossing_count"] == 0
    assert result["after_r2"]["crossing_count"] == 2


def test_external_pairing_is_fixed():
    exterior = [["A1", "A0"], ["B1", "B0"]]
    assert MODULE.glue_patch(MODULE.r2_patch(), exterior)["component_count"] == 2


def test_rejects_wrong_exterior_pairing():
    with pytest.raises(ValueError, match="exterior"):
        MODULE.glue_patch(MODULE.r2_patch(), [["A1", "B0"], ["B1", "A0"]])


def test_rejects_missing_crossing_decoration():
    patch = MODULE.r2_patch()
    patch["over_strands"].pop("Y")
    with pytest.raises(ValueError, match="over-strand"):
        MODULE.validate_patch(patch)


def test_rejects_crossing_with_wrong_incidence():
    patch = MODULE.r2_patch()
    patch["crossing_pairs"]["X"] = ("A", "A")
    with pytest.raises(ValueError, match="exactly"):
        MODULE.validate_patch(patch)


def test_scope_is_explicit():
    assert "not a rotation-system surgery" in MODULE.verify()["scope"]
