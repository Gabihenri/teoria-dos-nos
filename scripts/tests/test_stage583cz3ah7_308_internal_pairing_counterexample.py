import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_308_internal_pairing_counterexample.py"
SPEC = importlib.util.spec_from_file_location("ah7308", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_counterexample_is_admissible_and_has_exact_double_fibre():
    result = MODULE.verify()
    assert result["connected"]
    assert result["covering"]
    assert result["has_C4"]
    assert result["double_fibre_Y_representations"] == [7, 15]


def test_unique_external_slice_and_internal_decomposition():
    result = MODULE.verify()
    assert result["unique_external_slice"] == [16]
    assert result["q"] == 2 * result["a_without_toggle"] + result["u_unpaired_with_toggle"]
    assert result["q"] == 10


def test_naive_pairing_inequality_is_false():
    result = MODULE.verify()
    assert result["a_without_toggle"] == 2
    assert result["u_unpaired_with_toggle"] == 6
    assert result["u_unpaired_with_toggle"] > result["a_without_toggle"]
