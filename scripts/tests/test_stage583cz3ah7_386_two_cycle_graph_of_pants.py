import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py"
SPEC = importlib.util.spec_from_file_location("ah7386", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_four_vertex_five_edge_graph_has_two_stable_letters_and_genus_two():
    result = M.verify()["four_pants_two_cycle_graph"]
    assert result["graph"]["cycle_rank"] == 2
    assert len(result["stable_letters"]) == 2
    assert result["surface_classification"] == {"type":"orientable","genus":2}
    assert result["abelianized_rank"] == 5
    assert result["same_reduced_signature"]


def test_pair_of_pants_fixture_has_three_boundary_components():
    pants = M._pair_of_pants("fixture_")
    assert len(pants["boundary_components"]) == 3
    assert M.AH377.classify_surface(pants)["classification"] == {"type":"orientable","genus":0}


def test_graph_has_expected_cycle_rank():
    surfaces, gluings = M._graph_fixture()
    presentation = M.AH385.graph_of_surfaces_presentation(surfaces, gluings)
    assert presentation["graph"]["cycle_rank"] == 2
    assert len(presentation["stable_letters"]) == 2


def test_disconnected_graph_rejected():
    surfaces, gluings = M._graph_fixture()
    with pytest.raises(ValueError, match="connected"):
        M.AH385.graph_of_surfaces_presentation(surfaces, [gluings[0]])


def test_reused_boundary_component_rejected():
    surfaces, gluings = M._graph_fixture()
    invalid = [dict(edge) for edge in gluings]
    invalid[1]["left_boundary"] = invalid[0]["left_boundary"]
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.AH385.graph_of_surfaces_presentation(surfaces, invalid)
