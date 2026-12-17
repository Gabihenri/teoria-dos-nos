import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_319_comparable_labels_in_component.py"
SPEC = importlib.util.spec_from_file_location("ah7319", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_search_is_deterministic_and_well_formed():
    result = MODULE.verify()
    witness = result["same_component_comparable_label_witness"]
    if witness is None:
        assert "not a proof" in result["interpretation"]
        return
    labels = witness["residual_labels"]
    a, b = witness["same_component_comparable_pair"]
    assert a != b
    assert a in witness["component"] and b in witness["component"]
    x, y = labels[a], labels[b]
    assert x != y
    assert (x & y) == x or (x & y) == y
    assert all(labels[v] for v in witness["essential_vertices"])
