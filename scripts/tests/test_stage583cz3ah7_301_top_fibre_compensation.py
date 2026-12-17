import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_301_top_fibre_compensation.py"
SPEC = importlib.util.spec_from_file_location("ah7301_top_fibre", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_5x5_top_fibre_compensation_census():
    result = MODULE.census_5x5()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_multisets"] == 246239
    assert result["families_with_C4_internal_to_a_double_fibre_cover"] == 11085
    assert result["internal_C4_double_fibre_incidences"] == 12150
    assert result["minimum_top_fibre_size"] == 6
    assert result["maximum_internal_C4_double_fibres_in_one_family"] == 4
    assert result["minimum_top_energy_minus_internal_count"] == 14


def test_connected_covering_c4_filter_and_top_fibre():
    generators = (7, 11, 16, 1, 49, 49)
    assert MODULE.connected(generators)
    fibres = MODULE.fibre_map(generators)
    assert len(fibres[63]) == 12
