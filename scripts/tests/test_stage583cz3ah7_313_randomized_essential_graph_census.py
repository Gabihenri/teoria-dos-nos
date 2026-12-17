import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_313_randomized_essential_graph_census.py"
SPEC = importlib.util.spec_from_file_location("ah7313", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_second_six_generator_c4_witness():
    result = MODULE.witness_certificate()
    assert result["upper_fibre_size"] == 12
    assert result["essential_masks"] == [8, 9, 40, 41]
    assert result["essential_edges"] == [(8, 9), (8, 40), (9, 41), (40, 41)]
    assert (result["D"], result["P"], result["P_minus_D"]) == (4, 620, 616)


def test_seeded_sample_reproduces_exact_observed_graph_spectrum():
    result = MODULE.randomized_census(sample_size=150_000, seed=7313)
    assert result["admissible_families"] == 134210
    assert result["nonempty_unique_slice_incidences"] == 72632
    assert result["graph_types"] == {
        "cycle_C4": 28,
        "edge": 5062,
        "path_P3": 298,
        "singleton": 67244,
    }
    assert result["maximum_essential_vertices"] == 4
    assert result["maximum_essential_degree"] == 2
    assert result["maximum_essential_cycle_rank"] == 1
