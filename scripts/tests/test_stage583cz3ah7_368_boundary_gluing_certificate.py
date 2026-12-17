import importlib.util
from pathlib import Path
import pytest

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
M367=load("ah7367",ROOT/"verify_stage583cz3ah7_367_ribbon_patch_boundaries.py")
M=load("ah7368",ROOT/"verify_stage583cz3ah7_368_boundary_gluing_certificate.py")


def test_reverse_cyclic_pairing_for_zero_shift():
    r=M.certify_reversed_boundary_pairing(("a","b","c","d"),("w","x","y","z"))
    assert r["pairs"]==[["a","w"],["b","z"],["c","y"],["d","x"]]


def test_reverse_cyclic_pairing_for_nonzero_shift():
    r=M.certify_reversed_boundary_pairing(("a","b","c"),("x","y","z"),1)
    assert r["pairs"]==[["a","y"],["b","x"],["c","z"]]


def test_disk_glued_to_disk_is_sphere_topologically():
    r=M.verify()["disk_plus_disk"]
    assert (r["genus"],r["boundary_components"],r["chi"])==(0,0,2)


def test_annulus_glued_to_annulus_remains_annulus_topologically():
    r=M.verify()["annulus_plus_annulus"]
    assert (r["genus"],r["boundary_components"],r["chi"])==(0,2,0)


def test_selected_cycle_must_belong_to_patch():
    d=M367.disk_patch()
    with pytest.raises(ValueError,match="not a boundary"):
        M.glue_surface_data(d,d,("unknown",),d["boundary_cycles"][0])


def test_cycle_lengths_must_match():
    with pytest.raises(ValueError,match="equal lengths"):
        M.certify_reversed_boundary_pairing(("a","b"),("x",))


def test_duplicate_states_rejected():
    with pytest.raises(ValueError,match="distinct states"):
        M.certify_reversed_boundary_pairing(("a","a"),("x","y"))


def test_empty_cycle_rejected():
    with pytest.raises(ValueError,match="nonempty"):
        M.certify_reversed_boundary_pairing((),())


def test_all_cyclic_shifts_are_bijections():
    a=("a","b","c","d","e")
    b=("u","v","w","x","y")
    for shift in range(len(a)):
        r=M.certify_reversed_boundary_pairing(a,b,shift)
        assert len(r["pairs"])==5
        assert len({p[0] for p in r["pairs"]})==5
        assert len({p[1] for p in r["pairs"]})==5
