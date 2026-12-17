import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_300_c4_double_fibre_structure.py"
SPEC = importlib.util.spec_from_file_location("ah7300_c4_double_fibre", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

audit_4x4_locations = MODULE.audit_4x4_locations
structural_witness_6x6 = MODULE.structural_witness_6x6


def test_exact_4x4_c4_location_census():
    result = audit_4x4_locations()
    assert result["ordered_candidates"] == 50625
    assert result["connected_covering_C4_families"] == 30613
    assert result["double_fibre_incidences"] == 26640
    assert result["double_fibres_with_C4_inside_minimal_cover"] == 0
    assert result["C4_pair_category_incidences"] == {
        "cover_with_external": 27648,
        "external_pair": 17136,
        "redundant_with_cover": 9072,
        "redundant_with_external": 4608,
    }


def test_internal_C4_double_fibre_forces_large_top_fibre():
    result = structural_witness_6x6()
    assert result["connected"] is True
    assert result["covering"] is True
    assert result["double_fibre_union_mask"] == 31
    assert result["double_fibre_members"] == [7, 15]
    assert result["minimal_cover_mask"] == 7
    assert result["redundant_index_zero_based"] == 3
    assert result["C4_pairs_inside_minimal_cover"] == [(0, 1)]
    assert result["top_fibre_size"] == 12
    assert result["D"] == 6
    assert result["P"] == 396
    assert result["P_minus_D"] == 390
