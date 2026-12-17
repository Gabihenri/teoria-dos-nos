import importlib.util
from pathlib import Path
import pytest

BASE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ah7351_r2", BASE / "verify_stage583cz3ah7_351_reidemeister_ii_patch.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_insertion_and_inverse_are_exact():
    plain = MODULE.parallel_two_strand_patch()
    assert MODULE.remove_r2_bigoned(MODULE.insert_r2_bigoned(plain)) == plain


def test_boundary_pairing_and_strand_count_are_preserved():
    result = MODULE.verify()
    assert result["plain"]["boundary_pairing"] == result["after_r2"]["boundary_pairing"]
    assert result["plain"]["strands"] == result["after_r2"]["strands"] == 2


def test_exactly_two_crossings_are_added():
    result = MODULE.verify()
    assert (result["plain"]["crossings"], result["after_r2"]["crossings"]) == (0, 2)


def test_over_under_switches_between_crossings():
    assert MODULE.r2_bigoned_patch()["over_strands"] == {"X": "A", "Y": "B"}


def test_rejects_noncanonical_patches():
    with pytest.raises(ValueError, match="canonical"):
        MODULE.insert_r2_bigoned(MODULE.r2_bigoned_patch())
    with pytest.raises(ValueError, match="canonical"):
        MODULE.remove_r2_bigoned(MODULE.parallel_two_strand_patch())


def test_rejects_wrong_over_under_pattern():
    patch = MODULE.r2_bigoned_patch()
    patch["over_strands"] = {"X": "A", "Y": "A"}
    with pytest.raises(ValueError, match="opposite over/under"):
        MODULE.validate_r2_patch(patch)
