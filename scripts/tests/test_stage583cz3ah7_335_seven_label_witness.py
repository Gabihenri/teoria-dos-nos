import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_335_seven_label_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7335_witness", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

verify = MODULE.verify


def test_exact_lower_and_upper_fibres_and_unique_slice():
    result = verify()
    assert result["lower_fibre"] == [7, 15]
    assert result["upper_fibre"] == list(range(55, 64))
    assert result["unique_external_slice"] == 48


def test_seven_essential_vertices_form_one_component():
    result = verify()
    assert result["essential_vertices"] == list(range(8, 15))
    assert result["essential_components"] == [list(range(8, 15))]
    assert len(result["essential_edges"]) == 9


def test_all_seven_nonempty_residual_labels_are_realized():
    result = verify()
    labels = {tuple(v) for v in result["residual_labels"].values()}
    assert labels == {
        (1,), (2,), (3,), (1, 2), (1, 3), (2, 3), (1, 2, 3)
    }
    assert result["distinct_nonempty_residual_labels"] == 7


def test_family_passes_overlap_and_local_edge_conditions():
    result = verify()
    assert result["overlap_graph_connected"]
    assert result["maximum_pair_intersection_at_least_two"]
    assert result["every_essential_edge_has_comparable_labels"]
