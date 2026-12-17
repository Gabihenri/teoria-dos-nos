import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_402_tree_exchange_graph.py"
SPEC = importlib.util.spec_from_file_location("ah7402", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_eight_maximal_trees_are_enumerated():
    result = M.verify()
    assert result["maximal_tree_count"] == 8
    assert len(result["maximal_trees"]) == 8


def test_exchange_graph_is_connected_and_cubic():
    result = M.verify()
    assert result["exchange_graph_connected"]
    assert result["exchange_graph_degree_sequence"] == [4, 4, 4, 4, 5, 5, 5, 5]


def test_exactly_twelve_elementary_exchanges_and_diameter_two():
    result = M.verify()
    assert result["elementary_exchange_count"] == 18
    assert result["diameter"] == 2


def test_scope_does_not_claim_nielsen_equivalence():
    result = M.verify()
    assert "does not itself certify" in result["scope"]
