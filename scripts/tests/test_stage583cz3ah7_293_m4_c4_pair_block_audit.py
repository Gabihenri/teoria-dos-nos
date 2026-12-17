import importlib.util
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_293_m4_c4_pair_block_audit.py"
spec = importlib.util.spec_from_file_location("audit", P)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

def test_exact_m4_census_and_block_refinement():
    totals, maxima, _ = audit.census_m4()
    assert totals == {
        "covering_connected": 1094,
        "with_c4": 887,
        "c4_with_four_distinct_empty_block": 375,
    }
    assert maxima == {"all_c4": 8, "four_distinct_empty_block": 7}

def test_naive_pair_block_collision_claim_is_false():
    family = (0b0111, 0b1011, 0b1100, 0b1001)
    assert audit.connected(family)
    assert audit.c4_count(family) > 0
    a, b = family[:2]
    assert len({0, a, b, a | b}) == 4
    assert audit.mu(family) == 7
