import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_403_connector_route_exchanges.py"
SPEC = importlib.util.spec_from_file_location("ah7403", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_eighteen_exchange_route_certificates_exist():
    result = M.verify()
    assert result["maximal_tree_count"] == 8
    assert result["elementary_exchange_count"] == 18
    assert len(result["exchange_route_certificates"]) == 18


def test_each_exchange_is_a_fundamental_cycle_exchange():
    result = M.verify()
    assert result["all_exchanges_are_single_edge_swaps"]
    assert result["all_added_edges_create_fundamental_cycles"]
    assert result["all_removed_edges_lie_on_their_fundamental_cycles"]


def test_all_connector_routes_are_valid_for_each_exchange():
    result = M.verify()
    assert result["all_root_connector_routes_recomputed_and_validated"]
    assert all(
        item["all_source_and_target_connector_routes_valid"]
        for item in result["exchange_route_certificates"]
    )


def test_no_unproved_nielsen_claim_is_made():
    result = M.verify()
    assert "not yet Nielsen transformations" in result["scope"]
