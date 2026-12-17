import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_309_exchange_graph.py"
SPEC = importlib.util.spec_from_file_location("ah7309", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exchange_graph_is_connected_and_exact():
    result = MODULE.verify()
    assert result["vertex_count"] == 10
    assert result["edge_count"] == 15
    assert result["components"] == [[3, 7, 8, 9, 10, 11, 12, 13, 14, 15]]


def test_essential_covers_form_two_four_cycles_sharing_an_edge():
    result = MODULE.verify()
    assert result["essential_toggle"] == [8, 9, 10, 12, 13, 14]
    assert result["essential_edge_count"] == 7
    assert result["essential_cycles_one_based"] == [
        [8, 9, 13, 12, 8],
        [8, 10, 14, 12, 8],
    ]


def test_partial_unions_have_four_double_and_six_single_global_fibres():
    result = MODULE.verify()
    assert result["double_partial_vertices"] == [3, 7, 11, 15]
    assert result["unique_partial_vertices"] == [8, 9, 10, 12, 13, 14]
    assert result["double_partial_fibres"] == {
        3: [3, 11],
        7: [7, 15],
        11: [3, 11],
        15: [7, 15],
    }
