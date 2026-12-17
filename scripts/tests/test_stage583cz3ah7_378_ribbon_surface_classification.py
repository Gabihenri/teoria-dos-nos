import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_378_ribbon_surface_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7378", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


@pytest.mark.parametrize(
    "vertices,bands,expected,boundaries,chi",
    [
        ([("a",), ("b",)], [("a", "b")], {"type": "orientable", "genus": 0}, 1, 1),
        ([("a", "b")], [("a", "b")], {"type": "orientable", "genus": 0}, 2, 0),
        ([("a", "b", "A", "B")], [("a", "A"), ("b", "B")],
         {"type": "orientable", "genus": 1}, 1, -1),
    ],
)
def test_ribbon_thickenings_are_classified(vertices, bands, expected, boundaries, chi):
    result = M.classify_ribbon_surface(vertices, bands)
    assert result["surface"]["classification"] == expected
    assert result["surface"]["counts"]["boundary_components"] == boundaries
    assert result["surface"]["counts"]["euler_characteristic"] == chi
    assert result["cross_checks"] == {
        "euler_characteristic": "agree",
        "boundary_component_count": "agree",
    }


def test_invalid_ribbon_rotation_partition_is_rejected():
    with pytest.raises(ValueError):
        M.classify_ribbon_surface([("a",)], [("a", "b")])


def test_disconnected_ribbon_graph_is_rejected():
    with pytest.raises(ValueError, match="underlying ribbon graph must be connected"):
        M.classify_ribbon_surface([("a", "b"), ("c", "d")],
                                  [("a", "b"), ("c", "d")])


def test_ribbon_and_surface_euler_disagreement_is_detected(monkeypatch):
    original = M.AH377.classify_surface
    def altered(data):
        result = original(data)
        result["counts"]["euler_characteristic"] += 1
        return result
    monkeypatch.setattr(M.AH377, "classify_surface", altered)
    with pytest.raises(AssertionError, match="Euler characteristics disagree"):
        M.classify_ribbon_surface([("a",), ("b",)], [("a", "b")])
