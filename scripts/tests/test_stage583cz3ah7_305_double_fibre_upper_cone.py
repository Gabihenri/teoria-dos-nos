import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_305_double_fibre_upper_cone.py"
SPEC = importlib.util.spec_from_file_location("ah7305_upper_cone", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_upper_union_gets_a_pair_with_the_same_toggle():
    # Masks (1,2,3,13,28): Y=13 has representatives 8 and 9.
    generators = (1, 2, 3, 13, 28)
    fibres = MODULE.fibres_of(generators)
    data = MODULE.double_fibre_data(fibres)
    assert data[13] == 0
    # Z=29 is a strict superset and is also a double fibre.
    assert len(fibres[29]) == 2
    assert MODULE.double_fibre_data(fibres)[29] == 0
    lower_rep = min(fibres[13])
    upper_rep = min(fibres[29])
    pair = MODULE.extend_double_pair(generators, lower_rep, 0, upper_rep)
    assert pair[0] != pair[1]
    assert MODULE.union_of_subset(generators, pair[0]) == 29
    assert MODULE.union_of_subset(generators, pair[1]) == 29


def test_every_upper_fibre_contains_at_least_two_representations():
    generators = (1, 2, 3, 13, 28)
    fibres = MODULE.fibres_of(generators)
    data = MODULE.double_fibre_data(fibres)
    checks, nested = MODULE.verify_upper_cone(generators, fibres, data)
    assert checks > 0
    assert nested > 0


def test_double_fibre_data_requires_single_toggle():
    # A deliberately malformed fibre family must not be accepted as a double edge.
    try:
        MODULE.double_fibre_data({7: [1, 2]})
    except AssertionError:
        pass
    else:
        raise AssertionError("A two-bit difference must be rejected")


def test_exact_5x5_inclusion_census():
    result = MODULE.census_5x5()
    assert result["families_with_double_fibres"] == 167065
    assert result["nested_double_union_pairs"] == 104280
    assert result["maximum_nested_double_chain"] == 3
