import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_393_boundary_inclusion_transport.py"
SPEC = importlib.util.spec_from_file_location("ah7393", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_five_gluing_boundary_inclusions_agree_in_cellular_basis():
    result = M.verify()
    assert result["all_five_boundary_identifications_verified"]
    assert len(result["gluing_boundary_inclusions"]) == 5


def test_quotient_is_closed_orientable_genus_two_with_rank_five():
    result = M.verify()
    assert result["surface_classification"] == {"type": "orientable", "genus": 2}
    assert result["cellular_free_rank"] == 5


def test_each_gluing_records_degree_and_based_boundary_word():
    result = M.verify()
    for record in result["gluing_boundary_inclusions"]:
        assert record["map_degree"] in (-1, 1)
        assert record["equality_verified_after_tree_cotree_collapse"]
        assert isinstance(record["based_boundary_word_in_cellular_basis"], list)
