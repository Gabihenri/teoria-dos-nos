import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_360_internal_rotation_dependence.py"
SPEC=importlib.util.spec_from_file_location("ah7360",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


def test_same_interface_and_internal_graph_can_give_different_genus():
    r=M.examples()
    assert r["same_interface_order"]==["a0","a1","a2","a3"]
    assert r["planar_result"]["genus"]==0
    assert r["genus_one_result"]["genus"]==1


def test_gluing_pattern_is_identical():
    r=M.examples()
    assert r["same_gluing"]=="a_i paired with d_i for i=0,1,2,3"


def test_exhaustive_internal_rotation_enumeration():
    assert M.enumerate_internal_rotations()=={
        "total":216,"counts_by_genus":{0:36,1:180}
    }


def test_euler_characteristic_for_planar_example():
    s=M.examples()["planar_result"]
    assert (s["V"],s["E"],s["F_boundary"],s["C"],s["chi"],s["genus"])==(3,5,4,1,2,0)


def test_euler_characteristic_for_torus_example():
    s=M.examples()["genus_one_result"]
    assert (s["V"],s["E"],s["F_boundary"],s["C"],s["chi"],s["genus"])==(3,5,2,1,0,1)


def test_interface_order_is_not_claimed_as_induced_boundary_cycle():
    assert "not asserted to be the induced boundary cycle" in M.verify()["scope"]
