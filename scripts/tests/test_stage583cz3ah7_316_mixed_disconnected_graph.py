import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_316_mixed_disconnected_graph.py"
SPEC = importlib.util.spec_from_file_location("ah7316", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_mixed_disconnected_essential_graph():
    result = MODULE.verify()
    assert result["essential_components"] == [[66, 82, 322, 338], [96, 112]]
    assert result["component_sizes"] == [4, 2]
    assert result["cycle_rank"] == 1
    assert result["upper_fibre_size"] == 18
    assert result["P_minus_D"] == 524209
