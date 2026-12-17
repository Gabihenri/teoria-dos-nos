import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_310_unique_slice_exchange_census.py"
SPEC = importlib.util.spec_from_file_location("ah7310", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_5x5_unique_slice_census():
    result = MODULE.audit()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_families"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["unique_external_slice_incidences"] == 534290


def test_essential_vertices_never_form_cycles_in_this_census():
    result = MODULE.audit()
    assert result["essential_vertex_count_distribution"] == {
        0: 482060, 1: 51090, 2: 1140
    }
    assert result["maximum_essential_vertices"] == 2
    assert result["essential_cycle_rank_distribution"] == {0: 534290}
    assert result["nonempty_essential_subgraph_disconnected_cases"] == 0


def test_nonempty_essential_subgraphs_are_single_vertices_or_single_edges():
    result = MODULE.audit()
    assert result["two_essential_vertices_joined_by_one_edge_cases"] == 1140
    assert result["full_exchange_graph_disconnected_cases"] == 0
