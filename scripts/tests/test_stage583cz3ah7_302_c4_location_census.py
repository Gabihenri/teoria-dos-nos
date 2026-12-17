import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_302_c4_location_census.py"
SPEC = importlib.util.spec_from_file_location("ah7302_c4_locations", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_5x5_noninternal_location_census():
    result = MODULE.census_5x5_locations()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_multisets"] == 246239
    assert result["family_counts_by_category"] == {
        "cover_external": 151545,
        "external": 157395,
        "internal": 11085,
        "redundant_cover": 87450,
        "redundant_external": 55760,
    }
    assert result["double_fibre_incidences_by_category"] == {
        "cover_external": 276360,
        "external": 280810,
        "internal": 12150,
        "redundant_cover": 134920,
        "redundant_external": 81180,
    }
    assert result["minimum_top_fibre_size_by_category"] == {
        "internal": 6,
        "redundant_cover": 6,
        "redundant_external": 6,
        "cover_external": 4,
        "external": 4,
    }
    assert result["minimum_top_energy_minus_category_count"] == {
        "internal": 14,
        "redundant_cover": 12,
        "redundant_external": 12,
        "cover_external": -1,
        "external": 0,
    }
    assert result["minimum_global_P_minus_D_by_category"] == {
        "internal": 40,
        "redundant_cover": 27,
        "redundant_external": 38,
        "cover_external": 5,
        "external": 5,
    }


def test_top_only_compensation_counterexample():
    result = MODULE.witness_5x5()
    assert result["connected"] is True
    assert result["covering"] is True
    assert result["C4_pairs_zero_based"] == [(1, 4)]
    assert result["top_fibre_size"] == 4
    assert result["D"] == 7
    assert result["P"] == 12
    assert result["P_minus_D"] == 5
    assert len(result["double_fibre_certificates"]) == 7
