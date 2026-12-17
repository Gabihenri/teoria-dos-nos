import importlib.util
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_294_m5_fibre_pair_block_audit.py"
spec = importlib.util.spec_from_file_location("audit", P)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

def test_exact_5x5_multiset_census():
    totals, maximum, count, witness, hist, distinct, repeated, _ = audit.census()
    assert totals["connected_cover"] == 254596
    assert totals["with_c4"] == 246239
    assert maximum == 16
    assert count == 315
    assert sum(hist.values()) == 246239

def test_zero_local_collision_can_coexist_with_small_global_image():
    distinct = (1, 2, 3, 7, 27)
    repeated = (1, 1, 1, 7, 27)
    assert audit.c4_pairs(distinct)
    assert min(audit.local_collision_count(distinct, i, j)
               for i, j in audit.c4_pairs(distinct)) == 0
    assert audit.mu(distinct) == 7
    assert audit.c4_pairs(repeated)
    assert min(audit.local_collision_count(repeated, i, j)
               for i, j in audit.c4_pairs(repeated)) == 0
    assert audit.mu(repeated) == 5
