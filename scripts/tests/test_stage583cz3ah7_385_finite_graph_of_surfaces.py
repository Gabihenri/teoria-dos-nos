import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_385_finite_graph_of_surfaces.py"
SPEC = importlib.util.spec_from_file_location("ah7385", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
A = M.AH379


def _triangle():
    surfaces = [A._annulus(f"t{i}") for i in range(3)]
    edges = [
        {"left": 0, "right": 1, "left_boundary": 0, "right_boundary": 0},
        {"left": 1, "right": 2, "left_boundary": 1, "right_boundary": 0},
        {"left": 2, "right": 0, "left_boundary": 1, "right_boundary": 1},
    ]
    return surfaces, edges


def test_triangle_graph_has_one_stable_letter_and_torus_group():
    surfaces, edges = _triangle()
    result = M.compare_graph(surfaces, edges, [0, 0, 0], [-1, -1, -1])
    assert result["graph"]["cycle_rank"] == 1
    assert result["stable_letters"] == ["t1"]
    assert result["abelianized_rank"] == 2
    assert result["surface_classification"] == {"type": "orientable", "genus": 1}
    assert result["same_reduced_signature"]


def test_tree_graph_has_no_stable_letters():
    surfaces = [A._annulus(f"c{i}") for i in range(3)]
    edges = [
        {"left": 0, "right": 1, "left_boundary": 0, "right_boundary": 0},
        {"left": 1, "right": 2, "left_boundary": 1, "right_boundary": 0},
    ]
    result = M.compare_graph(surfaces, edges, [0, 0], [-1, -1])
    assert result["stable_letters"] == []
    assert result["abelianized_rank"] == 1
    assert result["same_reduced_signature"]


def test_disconnected_space_graph_is_rejected():
    with pytest.raises(ValueError, match="must be connected"):
        M.graph_of_surfaces_presentation(
            [A._annulus("a"), A._annulus("b"), A._annulus("c")],
            [{"left": 0, "right": 1, "left_boundary": 0, "right_boundary": 0}]
        )


def test_reused_boundary_component_is_rejected():
    surfaces = [A._annulus("a"), A._annulus("b"), A._annulus("c")]
    edges = [
        {"left": 0, "right": 1, "left_boundary": 0, "right_boundary": 0},
        {"left": 0, "right": 2, "left_boundary": 0, "right_boundary": 0},
    ]
    with pytest.raises(ValueError, match="cannot be paired more than once"):
        M.graph_of_surfaces_presentation(surfaces, edges)


def test_nonunit_degree_is_rejected():
    surfaces, edges = _triangle()
    with pytest.raises(ValueError, match="degree"):
        M.graph_of_surfaces_presentation(surfaces, edges, [1, 1, 0])
