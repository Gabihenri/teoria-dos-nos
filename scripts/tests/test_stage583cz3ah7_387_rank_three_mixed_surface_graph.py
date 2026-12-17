import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_387_rank_three_mixed_surface_graph.py"
SPEC = importlib.util.spec_from_file_location("ah7387", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_rank_three_graph_has_three_stable_letters_and_genus_three():
    result = M.verify()["mixed_five_vertex_graph"]
    assert result["graph"] == {"vertices":5,"edges":7,"cycle_rank":3}
    assert len(result["stable_letters"]) == 3
    assert result["surface_classification"] == {"type":"orientable","genus":3}
    assert result["euler_characteristic"] == -4
    assert result["abelianized_rank"] == 6
    assert result["exact_presentation_comparison_open"]\n    assert not result["same_relator_up_to_conjugacy_and_inversion"]


def test_fixture_mixes_four_pants_and_one_annulus():
    surfaces, gluings = M._graph_fixture()
    assert len(surfaces) == 5
    assert [len(s["boundary_components"]) for s in surfaces] == [3,3,3,3,2]
    assert len(gluings) == 7


def test_annulus_has_two_triangular_boundaries():
    annulus = M._triangular_annulus("test_")
    assert [len(c["edges"]) for c in annulus["boundary_components"]] == [3,3]
    classification = M.AH386.AH377.classify_surface(annulus)
    assert classification["classification"] == {"type":"orientable","genus":0}


def test_disconnected_graph_rejected():
    surfaces, gluings = M._graph_fixture()
    with pytest.raises(ValueError, match="connected"):
        M.AH385.graph_of_surfaces_presentation(surfaces, [gluings[0]])


def test_boundary_component_cannot_be_reused():
    surfaces, gluings = M._graph_fixture()
    invalid = [dict(edge) for edge in gluings]
    invalid[1]["left_boundary"] = invalid[0]["left_boundary"]
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.AH385.graph_of_surfaces_presentation(surfaces, invalid)
