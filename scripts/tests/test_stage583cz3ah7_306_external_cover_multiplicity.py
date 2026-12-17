import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_306_external_cover_multiplicity.py"
SPEC = importlib.util.spec_from_file_location("ah7306_external_covers", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_each_external_cover_produces_two_distinct_representations():
    generators = (1, 2, 3, 13, 21)
    fibres = MODULE.fibres_of(generators)
    params = {y: (lower, toggle) for y, lower, toggle
              in MODULE.double_fibre_parameters(fibres)}
    assert 13 in params
    lower, toggle = params[13]
    z = 29
    c = MODULE.external_cover_count(generators, 13, lower, toggle, z)
    assert c == 1
    assert len(fibres[z]) >= 2 * c


def test_cover_count_two_forces_upper_multiplicity_at_least_four():
    generators = (1, 2, 3, 13, 21)
    fibres = MODULE.fibres_of(generators)
    params = {y: (lower, toggle) for y, lower, toggle
              in MODULE.double_fibre_parameters(fibres)}
    found = False
    for y, (lower, toggle) in params.items():
        for z, reps in fibres.items():
            if y & z != y:
                continue
            c = MODULE.external_cover_count(generators, y, lower, toggle, z)
            if c >= 2:
                found = True
                assert len(reps) >= 2 * c >= 4
    assert found


def test_malformed_double_fibre_is_rejected():
    try:
        MODULE.double_fibre_parameters({7: [1, 2]})
    except AssertionError:
        pass
    else:
        raise AssertionError("A double fibre must differ in exactly one bit")
