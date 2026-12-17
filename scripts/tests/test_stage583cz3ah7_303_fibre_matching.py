import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_303_fibre_matching.py"
SPEC = importlib.util.spec_from_file_location("ah7303_matching", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_5x5_complete_matching_census():
    result = MODULE.census_5x5_matching()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_multisets"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["families_with_complete_matching"] == 167065
    assert result["maximum_double_fibres"] == 8
    assert result["double_fibre_count_histogram"] == {
        1: 77120, 2: 47865, 3: 25850, 4: 9965,
        5: 4410, 6: 1540, 7: 300, 8: 15,
    }
    assert result["number_of_large_fibres_used_histogram"] == {
        1: 123515, 2: 40740, 3: 2570, 4: 240,
    }
    assert result["minimum_global_P_minus_D"] == 5
    assert result["matching_failure"] is None


def test_explicit_matching_for_the_previous_witness():
    result = MODULE.witness_assignment()
    assert result["connected"] and result["covering"]
    assert result["double_unions"] == [3, 5, 7, 9, 11, 13, 15]
    assert result["assignment"] == {
        19: [3], 23: [5, 7], 27: [9, 11], 31: [13, 15]
    }
    assert result["top_fibre_capacity"] == 3
    assert result["D"] == 7 and result["P"] == 12
    assert result["P_minus_D"] == 5


def test_matching_respects_containment_and_capacity():
    generators = (1, 3, 5, 9, 19)
    fibres = MODULE.fibre_map(generators)
    result = MODULE.capacitated_fibre_matching(fibres)
    assert result["matched"]
    for large_union, assigned_doubles in result["assignment"].items():
        n = len(fibres[large_union])
        assert len(assigned_doubles) <= (n - 1) * (n - 3)
        assert all((y & large_union) == y for y in assigned_doubles)
