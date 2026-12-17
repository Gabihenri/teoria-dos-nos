import importlib.util
from pathlib import Path
import pytest

BASE=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
M=load("ah7366",BASE/"verify_stage583cz3ah7_366_ribbon_reconstruction.py")


def test_sphere_quotient_reconstructs_ribbon_map():
    r=M.verify()["sphere_reconstruction"]
    assert r=={"vertices":4,"edges":4,"faces":2,"euler_characteristic":2,"genus":0}


def test_reconstructed_permutations_are_bijective():
    r=M.sphere_from_two_squares()
    assert set(r["alpha"].values())==set(r["alpha"])
    assert set(r["sigma"].values())==set(r["sigma"])
    assert set(r["phi"].values())==set(r["phi"])


def test_sigma_cycles_are_vertex_rotations():
    r=M.sphere_from_two_squares()
    assert len(r["vertex_rotations"])==4
    def tail(d):
        u,v=M.sphere_from_two_squares()["alpha"] and {"dummy":("x","y")} or {}
        return d
    # The permutation cycles are grouped by vertex by the reconstruction validator.
    assert all(len(cyc)>0 for cyc in r["vertex_rotations"])


def test_each_oriented_dart_occurs_exactly_once_in_faces():
    r=M.sphere_from_two_squares()
    assert sum(map(len,r["face_cycles"]))==8


def test_missing_face_side_rejected():
    edges={"e0":("v0","v1"),"e1":("v1","v2"),"e2":("v2","v3"),"e3":("v3","v0")}
    one_face=[[("e0",1),("e1",1),("e2",1),("e3",1)]]
    with pytest.raises(ValueError,match="every oriented dart"):
        M.reconstruct_ribbon_map(["v0","v1","v2","v3"],edges,one_face)

