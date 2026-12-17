import importlib.util
from pathlib import Path
import pytest

BASE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7352_r3", BASE / "verify_stage583cz3ah7_352_reidemeister_iii_patch.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_r3_rewrite_and_inverse_are_exact():
    before = MODULE.r3_before_patch()
    after = MODULE.apply_r3(before)
    assert MODULE.apply_r3(after) == before


def test_preserves_strands_crossings_and_boundary_pairing():
    result = MODULE.verify()
    for key in ("strands", "crossings", "boundary_pairing"):
        assert result["before"][key] == result["after"][key]


def test_preserves_crossing_incidence_and_over_under():
    result = MODULE.verify()
    assert result["before"]["crossing_pairs"] == result["after"]["crossing_pairs"]
    assert result["before"]["over_strands"] == result["after"]["over_strands"]


def test_reverses_order_on_each_strand():
    result = MODULE.verify()
    assert result["before"]["orders"] == {
        "A": ["X", "Y"], "B": ["X", "Z"], "C": ["Y", "Z"]
    }
    assert result["after"]["orders"] == {
        "A": ["Y", "X"], "B": ["Z", "X"], "C": ["Z", "Y"]
    }


def test_rejects_wrong_over_under_assignment():
    patch = MODULE.r3_before_patch()
    patch["over_strands"] = {"X": "A", "Y": "C", "Z": "B"}
    with pytest.raises(ValueError, match="over/under"):
        MODULE.validate_r3_patch(patch)


def test_rejects_noncanonical_crossing_order():
    patch = MODULE.r3_before_patch()
    patch["strands"]["A"] = ["A0", "X", "Z", "A1"]
    with pytest.raises(ValueError):
        MODULE.validate_r3_patch(patch)


def test_rejects_noncanonical_patch_for_rewrite():
    with pytest.raises(ValueError, match="canonical"):
        MODULE.apply_r3({"boundary_terminals": [], "strands": {},
                          "crossings": [], "crossing_pairs": {}, "over_strands": {}})
