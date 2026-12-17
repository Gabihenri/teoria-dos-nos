import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_299_double_fibre_compensation.py"
SPEC = importlib.util.spec_from_file_location("ah7299_double_fibre", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

census_4x4 = MODULE.census_4x4
double_fibre_certificate = MODULE.double_fibre_certificate


def test_double_fibre_must_be_a_boolean_lattice_cover_edge():
    # B0={1}, B1={1,2}; the union {1,2} has exactly the
    # two representations {1} and {0,1}, encoded as subsets 2 and 3.
    assert double_fibre_certificate((1, 3), [2, 3]) == (2, 0)
    # Incomparable subsets cannot form a fibre of cardinality exactly two:
    # their join would be a third representation.
    assert double_fibre_certificate((1, 3), [1, 2]) is None
    # Comparable subsets differing in two indices force intermediate
    # subsets into the same fibre, so they cannot be a double fibre.
    assert double_fibre_certificate((1, 1, 1), [1, 7]) is None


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
