import importlib.util
from pathlib import Path
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_348_plane_diagram_schema.py"
SPEC = importlib.util.spec_from_file_location("ah7348_plane_diagram", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_one_crossing_projection_is_a_connected_sphere_map():
    result = MODULE.one_crossing_unknot_projection()
    assert result["vertices"] == 1
    assert result["edges"] == 2
    assert result["faces"] == 3
    assert result["euler_characteristic"] == 2
    assert result["crossings"] == 1
    assert result["projection_components"] == 1


def test_one_crossing_example_has_one_closed_strand_component():
    result = MODULE.one_crossing_unknot_projection()
    assert result["strand_components"] == 1


def test_rejects_non_opposite_crossing_pairing():
    with pytest.raises(ValueError, match="opposite"):
        MODULE.validate_plane_diagram(
            edge_pairs=[(0, 1), (2, 3)],
            vertex_rotations={0: [0, 1, 2, 3]},
            crossings={0: [(0, 1), (2, 3)]},
            over_strands={0: (0, 1)},
        )


def test_rejects_missing_over_under_choice():
    with pytest.raises(ValueError, match="over-strand"):
        MODULE.validate_plane_diagram(
            edge_pairs=[(0, 1), (2, 3)],
            vertex_rotations={0: [0, 1, 2, 3]},
            crossings={0: [(0, 2), (1, 3)]},
            over_strands={0: (0, 1)},
        )


def test_scope_is_not_an_isotopy_invariant_claim():
    assert "not an isotopy or knot-invariant computation" in MODULE.one_crossing_unknot_projection()["scope"]
