import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_382_van_kampen_pushout.py"
SPEC = importlib.util.spec_from_file_location("ah7382", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
AH379 = M.AH379


def test_disk_boundary_pushout_is_trivial_after_abelianization():
    result = M.van_kampen_pushout(
        AH379._polygon("l", 4), AH379._polygon("r", 4), [(0, 0)], [-1]
    )
    assert M._abelianized_rank(result) == 0


def test_annulus_capped_by_disk_kills_boundary_generator():
    result = M.van_kampen_pushout(
        AH379._annulus("a"), AH379._polygon("d", 4), [(0, 0)], [-1]
    )
    assert M._abelianized_rank(result) == 0
    assert any(r["source"] == "boundary_identification" for r in result["relators"])


def test_annulus_annulus_pushout_has_one_free_abelianized_generator():
    result = M.van_kampen_pushout(
        AH379._annulus("a"), AH379._annulus("b"), [(0, 0)], [-1]
    )
    assert M._abelianized_rank(result) == 1


def test_boundary_degree_changes_identification_word():
    left, right = AH379._annulus("l"), AH379._annulus("r")
    reversing = M.van_kampen_pushout(left, right, [(0, 0)], [-1])
    preserving = M.van_kampen_pushout(left, right, [(0, 0)], [1])
    assert reversing["boundary_identification"]["map_degree"] == -1
    assert preserving["boundary_identification"]["map_degree"] == 1
    assert reversing["boundary_identification"]["left"] != []


def test_multiple_circle_intersections_are_rejected_explicitly():
    with pytest.raises(ValueError, match="exactly one connected boundary-circle"):
        M.van_kampen_pushout(
            AH379._annulus("a"), AH379._annulus("b"), [(0, 0), (1, 1)], [-1, -1]
        )
