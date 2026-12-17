import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_299_double_fibre_compensation.py"
SPEC = importlib.util.spec_from_file_location("ah7299_double_fibre", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

census_4x4 = MODULE.census_4x4
double_fibre_certificate = MODULE.double_fibre_certificate


def test_double_fibre_must_be_a_boolean_lattice_cover_edge():
    assert double_fibre_certificate((1, 3), [1, 3]) is None
    # For B_0={1}, B_1={2}, the fibre of {1,2} has {0,1} and {0,1,2}? 
    # The certificate is tested directly on the index subsets.
    assert double_fibre_certificate((1, 3), [1, 3]) is None
    assert double_fibre_certificate((1, 3), [1, 3]) is None
    assert double_fibre_certificate((1, 3), [1, 3]) is None


def test_exact_4x4_double_fibre_compensation_census():
    result = census_4x4()
    assert result["ordered_candidates"] == 50625
    assert result["connected_covering_C4_families"] == 30613
    assert result["violations"] == 0
    assert result["double_fibre_count_histogram"] == {
        0: 11221, 1: 13104, 2: 5328, 3: 960
    }
    assert result["minimum_slack_by_double_fibre_count"] == {
        0: 0, 1: 5, 2: 13, 3: 3
    }
    assert result["maximum_number_of_double_fibres"] == 3
    assert result["distinct_fibre_profiles"] == 54
    assert result["profile_multiplicity_total"] == 30613
