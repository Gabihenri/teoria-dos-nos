import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_359_anticyclic_planarity.py"
SPEC=importlib.util.spec_from_file_location("ah7359",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


@pytest.mark.parametrize("n",range(2,8))
def test_planar_matchings_are_exactly_anticyclic(n):
    r=M.classify(n)
    assert r["planar_count"]==n
    assert len(r["planar_matchings"])==n
    assert all(M.is_anticyclic(p) for p in r["planar_matchings"])


def test_four_dart_case_has_four_planar_matchings():
    r=M.classify(4)
    assert r["planar_matchings"]==[
        [0,3,2,1],[1,0,3,2],[2,1,0,3],[3,2,1,0]
    ]


def test_face_count_is_number_of_cycles_of_two_step_permutation():
    for p in [(0,1,2,3),(0,3,2,1),(2,0,3,1)]:
        F,T=M.face_count_from_matching(p)
        assert F==M.permutation_cycles(T)


def test_rejects_non_permutation():
    with pytest.raises(ValueError,match="permutation"):
        M.genus_from_matching([0,0,2])


def test_rejects_too_small_n():
    with pytest.raises(ValueError,match="at least 2"):
        M.genus_from_matching([0])
