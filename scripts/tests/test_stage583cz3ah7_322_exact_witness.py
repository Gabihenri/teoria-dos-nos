import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_322_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7322_exact", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_certificate_recomputes():
    result = MODULE.verify()
    assert result["distinct_residual_label_count"] == 5
    assert result["components"] == [[4, 132, 260, 388, 516, 772]]


def test_redundant_generator_has_three_elements():
    assert MODULE.GENERATORS[MODULE.TOGGLE].bit_count() == 3


def test_five_distinct_residual_labels_are_nonempty_subsets():
    values = set(MODULE.LABELS.values())
    assert values == {128, 512, 640, 768, 896}
    assert len(values) == 5
    assert all(value for value in values)
    assert all(not (value & ~MODULE.GENERATORS[MODULE.TOGGLE]) for value in values)


def test_each_edge_joins_comparable_labels():
    for a, b in MODULE.EDGES:
        left, right = MODULE.LABELS[a], MODULE.LABELS[b]
        assert (left & right) in (left, right)
