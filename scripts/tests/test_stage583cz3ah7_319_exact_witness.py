import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_319_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7319_exact", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_witness_has_three_labels_in_one_component():
    result = MODULE.verify()
    assert result["components"] == [[8, 10, 12]]
    assert result["distinct_residual_label_count"] == 3
    assert result["residual_labels_as_sets"] == {
        8: [6, 8, 10], 10: [10], 12: [8]
    }


def test_comparable_edges_and_incomparable_leaves():
    result = MODULE.verify()
    labels = result["residual_labels_as_sets"]
    assert set(labels[10]).issubset(labels[8])
    assert set(labels[12]).issubset(labels[8])
    assert not set(labels[10]).issubset(labels[12])
    assert not set(labels[12]).issubset(labels[10])
