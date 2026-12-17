import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_358_boundary_pairing_genus.py"
SPEC=importlib.util.spec_from_file_location("ah7358",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


def test_all_24_boundary_bijections_are_classified():
    r=M.enumerate_pairings()
    assert r["total_pairings"]==24
    assert r["counts_by_genus"]=={0:4,1:20}


def test_planar_matching_has_genus_zero():
    l=M.four_dart_patch("l"); r=M.four_dart_patch("r")
    s=M.glue_two_four_dart_patches(l,r,list(zip(l["boundary"],r["boundary"])))
    assert s["genus"]==0 and s["F_boundary"]==4


def test_nonplanar_matching_has_genus_one():
    l=M.four_dart_patch("l"); r=M.four_dart_patch("r")
    matching=list(zip(l["boundary"],list(reversed(r["boundary"]))))
    s=M.glue_two_four_dart_patches(l,r,matching)
    assert s["genus"]==1 and s["F_boundary"]==2


def test_rejects_incomplete_bijection():
    l=M.four_dart_patch("l"); r=M.four_dart_patch("r")
    with pytest.raises(ValueError,match="bijection"):
        M.glue_two_four_dart_patches(l,r,[("l0","r0")])


def test_rejects_repeated_boundary_dart():
    l=M.four_dart_patch("l"); r=M.four_dart_patch("r")
    with pytest.raises(ValueError,match="bijection|repeats"):
        M.glue_two_four_dart_patches(l,r,[("l0","r0"),("l0","r1"),("l2","r2"),("l3","r3")])


def test_euler_genus_formula():
    r=M.enumerate_pairings()
    for row in r["all_results"]:
        assert row["genus"]==(2*row["C"]-row["chi"])//2
