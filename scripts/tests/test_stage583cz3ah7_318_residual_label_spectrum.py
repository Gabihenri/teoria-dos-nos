import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_318_residual_label_spectrum.py"
SPEC = importlib.util.spec_from_file_location("ah7318", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_residual_label_spectrum():
    result = MODULE.verify()
    assert result["possible_nonempty_residual_labels"] == 7
    assert result["realized_residual_labels"] == [2, 64]
    assert result["component_count"] == 2


def test_residual_labels_are_constant_on_each_component():
    result = MODULE.verify()
    assert result["components"] == [[66, 82, 322, 338], [96, 112]]
    labels = result["residual_label_by_vertex"]
    assert {labels[v] for v in result["components"][0]} == {2}
    assert {labels[v] for v in result["components"][1]} == {64}
