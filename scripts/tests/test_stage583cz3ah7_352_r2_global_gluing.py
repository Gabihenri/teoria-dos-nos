import importlib.util
from pathlib import Path
import pytest

BASE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ah7352_glue", BASE / "verify_stage583cz3ah7_352_r2_global_gluing.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_global_r2_fixtures_are_planar():
    result = MODULE.verify()
    assert result["before"]["euler_expression"] == 2 * result["before"]["projection_components"]
    assert result["after_r2"]["euler_expression"] == 2 * result["after_r2"]["projection_components"]


def test_two_closed_strand_components_are_preserved():
    result = MODULE.verify()
    assert result["before"]["strand_components"] == result["after_r2"]["strand_components"] == 2


def test_projection_connectivity_changes_as_expected():
    result = MODULE.verify()
    assert result["before"]["projection_components"] == 2
    assert result["after_r2"]["projection_components"] == 1


def test_face_boundary_cycles_are_preserved():
    result = MODULE.verify()
    assert result["before"]["face_cycles"] == result["after_r2"]["face_cycles"] == 4


def test_invalid_euler_map_is_rejected():
    diagram = MODULE.global_r2_bigon()
    diagram["vertex_rotations"][1] = [2, 3, 7, 6]
    with pytest.raises(ValueError):
        MODULE.validate_global_map(diagram)


def test_scope_is_limited_to_explicit_fixtures():
    assert "not an arbitrary" in MODULE.verify()["scope"]
