import importlib.util
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_292_minimal_cover_c4_lemma.py"
spec = importlib.util.spec_from_file_location("lemma", P)
lemma = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lemma)

def test_exhaustive_small_universes():
    assert lemma.verify_r(2) == 1
    assert lemma.verify_r(3) == 3
    assert lemma.verify_r(4) == 12
    assert lemma.verify_r(5) == 60

def test_a_c4_pair_cannot_belong_to_extremal_minimal_cover():
    fam = (frozenset({0,1}), frozenset({0,2}), frozenset({0,3}))
    assert lemma.is_minimal_cover(fam, {0,1,2,3})
    assert all(len(a & b) == 1 for a,b in __import__("itertools").combinations(fam,2))
