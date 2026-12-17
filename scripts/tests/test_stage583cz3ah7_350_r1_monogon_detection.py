import importlib.util
from pathlib import Path
import sys
import pytest

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
SCRIPT = BASE / "verify_stage583cz3ah7_350_r1_monogon_detection.py"
SPEC = importlib.util.spec_from_file_location("ah7350_r1_detect", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_detects_monogon_candidates_in_canonical_kink():
    from verify_stage583cz3ah7_349_reidemeister_i_rewrite import one_crossing_kink
    assert MODULE.find_r1_monogon_candidates(one_crossing_kink()) == [
        (0, (0, 1)), (0, (2, 3))
    ]


def test_detects_only_the_loop_at_crossing_in_mixed_map():
    mixed = {
        "edge_pairs": [(0, 4), (1, 2), (3, 5)],
        "vertex_rotations": {0: [0, 1, 2, 3], 1: [4, 5]},
        "crossings": {0: [(0, 2), (1, 3)]},
        "over_strands": {0: (0, 2)},
    }
    assert MODULE.find_r1_monogon_candidates(mixed) == [(0, (1, 2))]


def test_rejects_invalid_plane_map_before_detection():
    with pytest.raises(ValueError):
        MODULE.find_r1_monogon_candidates({
            "edge_pairs": [], "vertex_rotations": {},
            "crossings": {}, "over_strands": {}
        })


def test_result_is_deterministic_and_sorted():
    from verify_stage583cz3ah7_349_reidemeister_i_rewrite import one_crossing_kink
    diagram = one_crossing_kink()
    assert MODULE.find_r1_monogon_candidates(diagram) == MODULE.find_r1_monogon_candidates(diagram)
