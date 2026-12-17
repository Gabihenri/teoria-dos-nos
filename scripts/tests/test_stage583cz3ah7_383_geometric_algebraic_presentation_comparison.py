import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_383_geometric_algebraic_presentation_comparison.py"
SPEC = importlib.util.spec_from_file_location("ah7383", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
AH379 = M.AH379


def test_disk_disk_geometric_and_algebraic_presentations_match():
    result = M.compare_single_boundary_gluing(
        AH379._polygon("dl", 4), AH379._polygon("dr", 4)
    )
    assert result["same_reduced_signature"]
    assert result["geometric"]["abelianized_rank"] == 0


def test_annulus_disk_geometric_and_algebraic_presentations_match():
    result = M.compare_single_boundary_gluing(
        AH379._annulus("a"), AH379._polygon("d", 4)
    )
    assert result["same_reduced_signature"]
    assert result["geometric"]["abelianized_rank"] == 0


def test_annulus_annulus_geometric_and_algebraic_presentations_match():
    result = M.compare_single_boundary_gluing(
        AH379._annulus("a"), AH379._annulus("b")
    )
    assert result["same_reduced_signature"]
    assert result["geometric"]["abelianized_rank"] == 1


def test_unit_tietze_elimination_preserves_abelianized_rank():
    presentation = {
        "generators": ["x", "y"],
        "relators": [
            {"word": [("x", 1), ("y", 1)]},
            {"word": [("y", 2)]},
        ],
    }
    reduced = M.tietze_eliminate_units(presentation)
    assert reduced["generators"] == ["y"]
    assert M._abelianized_rank(presentation) == M._abelianized_rank(reduced)


def test_non_unit_occurrence_is_not_eliminated():
    presentation = {
        "generators": ["x"],
        "relators": [{"word": [("x", 2)]}],
    }
    reduced = M.tietze_eliminate_units(presentation)
    assert reduced["generators"] == ["x"]
    assert reduced["relators"][0]["word"] == [("x", 2)]
