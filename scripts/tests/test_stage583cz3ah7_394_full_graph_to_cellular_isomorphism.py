import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py"
SPEC = importlib.util.spec_from_file_location("ah7394", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_full_graph_of_spaces_relators_map_to_identity():
    result = M.verify()
    assert result["all_graph_presentation_relators_vanish"]


def test_graph_presentation_reduces_to_free_group_rank_five():
    result = M.verify()
    assert result["graph_presentation_generator_count"] == 118
    assert result["graph_presentation_relator_count"] == 113
    assert len(result["tietze_survivors"]) == 5
    assert result["tietze_elimination_count"] == 113


def test_surviving_generators_generate_cellular_free_group():
    result = M.verify()
    assert result["survivor_image_subgroup_graph"]["is_full_rose"]
    assert result["survivor_images_generate_cellular_free_group"]
    assert result["both_compositions_verified"]


def test_quotient_is_genus_two_with_two_boundary_components_and_rank_five():
    result = M.verify()
    assert result["quotient_surface"] == {"type": "orientable", "genus": 2}
    assert result["cellular_basis_rank"] == 5
    assert result["quotient_counts"]["boundary_components"] == 2
