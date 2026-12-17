import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_396_local_tree_transport.py"
SPEC = importlib.util.spec_from_file_location("ah7396", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_sixteen_local_tree_combinations_are_evaluated():
    result = M.verify()
    assert result["vertex_surface_count"] == 4
    assert result["local_tree_variant_counts"] == [2, 2, 2, 2]
    assert result["total_local_tree_configurations"] == 16
    assert result["verified_configurations"] == 16


def test_all_graph_relators_and_boundary_identifications_transport():
    result = M.verify()
    assert result["all_relators_vanish_in_every_configuration"]
    assert result["all_five_boundary_identifications_vanish_in_every_configuration"]


def test_each_local_tree_choice_preserves_the_rank_five_group():
    result = M.verify()
    assert result["presentation_generator_counts"] == [118]
    assert result["presentation_relator_counts"] == [113]
    assert result["tietze_elimination_counts"] == [113]
    assert result["survivor_images_generate_cellular_F5_in_every_configuration"]


def test_quotient_surface_and_cellular_rank_are_unchanged():
    result = M.verify()
    assert result["quotient"] == {
        "classification": {"type": "orientable", "genus": 2},
        "boundary_components": 2,
        "cellular_free_rank": 5,
    }
