import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7374", ROOT / "verify_stage583cz3ah7_374_ribbon_regularity_audit.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_disk_spine_and_boundary_are_regular_1_complexes():
    result = M.audit_ribbon_regularity(*M.disk_fixture())
    assert result["graph_spine_regular_1_cw"]
    assert result["all_boundary_circle_cw_regular"]
    assert result["loop_edge_indices"] == []
    assert result["boundary_components_audit"][0]["length"] == 2


def test_annulus_core_loop_is_a_nonregular_graph_1_cell():
    result = M.audit_ribbon_regularity(*M.annulus_fixture())
    assert not result["graph_spine_regular_1_cw"]
    assert result["loop_edge_indices"] == [0]
    assert result["edge_cells"][0]["endpoint_vertex_indices"] == [0, 0]
    assert not result["edge_cells"][0]["closed_cell_is_interval"]


def test_annulus_boundary_components_are_one_edge_circles():
    result = M.audit_ribbon_regularity(*M.annulus_fixture())
    assert [x["length"] for x in result["boundary_components_audit"]] == [1, 1]
    assert not result["all_boundary_circle_cw_regular"]
    assert all(
        x["obstruction"] is not None
        for x in result["boundary_components_audit"]
    )


def test_two_edge_circle_is_regular():
    result = M.audit_ribbon_regularity(
        [("a",), ("b",)], [("a", "b")]
    )
    boundary = result["boundary_components_audit"][0]
    assert boundary["length"] == 2
    assert boundary["regular_circle_cw"]
    assert boundary["sides"][0]["tail_corner"] != boundary["sides"][0]["head_corner"]


def test_parallel_edges_between_distinct_vertices_are_regular():
    result = M.audit_ribbon_regularity(
        [("a", "b"), ("c", "d")],
        [("a", "c"), ("b", "d")]
    )
    assert result["graph_spine_regular_1_cw"]
    assert result["loop_edge_indices"] == []


def test_rotation_system_does_not_claim_two_cells_or_pl():
    result = M.audit_ribbon_regularity(*M.disk_fixture())
    assert "not supplied" in result["2_cell_status"]
    assert "not certified" in result["pl_status"]


def test_disconnected_input_rejected_by_base_ribbon_analyzer():
    with pytest.raises(ValueError, match="connected"):
        M.audit_ribbon_regularity(
            [("a",), ("b",), ("c",), ("d",)],
            [("a", "b"), ("c", "d")]
        )


def test_invalid_edge_pair_rejected():
    with pytest.raises(ValueError, match="distinct darts"):
        M.audit_ribbon_regularity([("a",)], [("a", "a")])
