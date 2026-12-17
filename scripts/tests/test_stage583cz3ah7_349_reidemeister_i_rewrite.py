import importlib.util
from pathlib import Path
import pytest

BASE = Path(__file__).resolve().parents[1]
for path in (BASE,):
    import sys
    sys.path.insert(0, str(path))
SCRIPT = BASE / "verify_stage583cz3ah7_349_reidemeister_i_rewrite.py"
SPEC = importlib.util.spec_from_file_location("ah7349_r1", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_r1_insertion_and_inverse_are_exact():
    plain = MODULE.zero_crossing_circle()
    kinked = MODULE.add_r1_kink(plain)
    assert MODULE.remove_r1_kink(kinked) == plain


def test_r1_preserves_components_and_sphere_euler_characteristic():
    result = MODULE.verify()
    assert result["plain"]["projection_components"] == result["after_r1"]["projection_components"] == 1
    assert result["plain"]["strand_components"] == result["after_r1"]["strand_components"] == 1
    assert result["plain"]["euler_characteristic"] == result["after_r1"]["euler_characteristic"] == 2


def test_r1_changes_crossing_count_by_one():
    result = MODULE.verify()
    assert result["plain"]["crossings"] == 0
    assert result["after_r1"]["crossings"] == 1


def test_rejects_noncanonical_patch():
    with pytest.raises(ValueError, match="canonical"):
        MODULE.add_r1_kink({"edge_pairs": [], "vertex_rotations": {}, "crossings": {}, "over_strands": {}})
    with pytest.raises(ValueError, match="canonical"):
        MODULE.remove_r1_kink(MODULE.zero_crossing_circle())


def test_scope_is_explicitly_limited():
    assert "not R2/R3" in MODULE.verify()["scope"]
