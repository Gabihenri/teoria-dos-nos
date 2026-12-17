import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_347_cube_cycle_conservation.py"
SPEC = importlib.util.spec_from_file_location("ah7347_cube_cycles", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_essential_graph_is_punctured_three_cube():
    result = MODULE.verify()
    assert result["graph_vertices"] == 7
    assert result["graph_edges"] == 9
    assert result["graph_isomorphism"] == "Q3 with the empty-label vertex removed"


def test_edge_transitions_remove_the_private_coordinate():
    result = MODULE.verify()
    assert len(result["edge_transition_certificate"]) == 9
    assert all(len(row["removed_coordinates"]) == 1
               for row in result["edge_transition_certificate"])


def test_three_independent_square_cycles_close_coordinatewise():
    result = MODULE.verify()
    assert result["cycle_rank"] == 3
    assert len(result["independent_square_cycles"]) == 3
    assert result["all_cycle_coordinate_balances_zero"]


def test_scope_does_not_claim_knot_diagram_realizability():
    assert "not a theorem about realizability by knot diagrams" in MODULE.verify()["scope"]
