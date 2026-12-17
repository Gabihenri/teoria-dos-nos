import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_317_residual_obstruction_map.py"
SPEC = importlib.util.spec_from_file_location("ah7317", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_missing_set_map_is_antichain_across_components():
    result = MODULE.verify()
    assert result["missing_sets_by_vertex"] == {
        66: 2, 82: 2, 96: 64, 112: 64, 322: 2, 338: 2
    }
    assert result["component_missing_labels"] == [2, 64]
    assert result["labels_are_incomparable"] is True


def test_each_exchange_edge_has_comparable_obstructions():
    result = MODULE.verify()
    for left, right in result["edge_endpoint_missing_sets"].values():
        assert MODULE.comparable(left, right)
