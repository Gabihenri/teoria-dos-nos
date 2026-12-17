import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_321_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7321_exact", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_certificate_recomputes():
    result = MODULE.verify()
    assert result["distinct_residual_label_count"] == 4
    assert result["components"] == [[1, 3, 33, 35, 257, 259]]


def test_redundant_generator_has_three_elements():
    assert MODULE.GENERATORS[MODULE.TOGGLE].bit_count() == 3


def test_residual_labels_are_four_distinct_nonempty_subsets():
    values = set(MODULE.LABELS.values())
    assert len(values) == 4
    assert all(value for value in values)
    assert all(not (value & ~MODULE.GENERATORS[MODULE.TOGGLE]) for value in values)


def test_labels_form_a_four_element_poset_not_a_chain():
    values = set(MODULE.LABELS.values())
    assert values == {2, 256, 258, 262}
    assert (2 & 256) == 0
    assert (2 & 258) == 2
    assert (256 & 258) == 256
    assert (258 & 262) == 258
