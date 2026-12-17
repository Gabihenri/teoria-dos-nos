import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_375_ribbon_to_cw_gluing.py"
SPEC = importlib.util.spec_from_file_location("ah7375", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


DISK = ([("a",), ("b",)], [("a", "b")])


def test_ribbon_adapter_exports_all_cells_and_boundary_cycle():
    result = M.ribbon_to_cw_complex(*DISK)
    complex_data = result["complex"]
    assert len(complex_data["vertices"]) == 4
    assert len(complex_data["edges"]) == 6
    assert len(complex_data["faces"]) == 3
    assert len(complex_data["boundary_components"]) == 1
    assert len(complex_data["boundary_components"][0]["edges"]) == 4


def test_two_ribbon_disks_compose_to_sphere():
    result = M.compose_ribbon_presentations(DISK, DISK, [(0, 0)], [0])
    assert result["quotient"]["quotient_counts"] == {
        "vertices": 4, "edges": 8, "faces": 6, "euler_characteristic": 2
    }


@pytest.mark.parametrize("offset", range(4))
def test_integrated_pipeline_accepts_every_quadrilateral_offset(offset):
    result = M.compose_ribbon_presentations(DISK, DISK, [(0, 0)], [offset])
    assert result["quotient"]["quotient_counts"]["euler_characteristic"] == 2


def test_ribbon_boundary_extraction_matches_ah373_boundary_component_count():
    ribbon = ([( "a", "b")], [("a", "b")])
    converted = M.ribbon_to_cw_complex(*ribbon)
    source_count = converted["source_presentation"]["boundary"]["component_count"]
    assert len(converted["complex"]["boundary_components"]) == source_count == 2


def test_gluing_requires_matching_boundary_subdivision():
    disk = ([( "a",), ("b",)], [("a", "b")])
    annulus = ([( "x", "y")], [("x", "y")])
    with pytest.raises(ValueError, match="equal subdivisions"):
        M.compose_ribbon_presentations(disk, annulus, [(0, 0)])
