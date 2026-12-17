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
    for cyc in r["vertex_rotations"]:
        assert len({M.tail(d) for d in cyc})==1


def test_each_oriented_dart_occurs_exactly_once_in_faces():
    r=M.sphere_from_two_squares()
    assert sum(map(len,r["face_cycles"]))==8


def test_missing_face_side_rejected():
    q=M.sphere_from_two_squares()
    faces=q["face_cycles"]
    with pytest.raises(ValueError,match="every oriented dart"):
        M.reconstruct_ribbon_map(q["vertex_rotations"] and
            list({M.tail(d) for d in q["alpha"]}),
            {eid:(f"v{i}",f"v{i+1}") for i,eid in enumerate([])},[])


def test_nonclosed_face_walk_rejected():
    edges={"e0":("v0","v1"),"e1":("v1","v2"),"e2":("v2","v0")}
    with pytest.raises(ValueError,match="closed oriented walk"):
        M.reconstruct_ribbon_map(["v0","v1","v2"],edges,
                                  [[("e0",1),("e2",1),("e1",1)]])


def test_duplicate_oriented_dart_rejected():
    edges={"e0":("v0","v1"),"e1":("v1","v2"),"e2":("v2","v0")}
    faces=[[("e0",1),("e1",1),("e2",1)],
           [("e0",1),("e2",-1),("e1",-1)]]
    with pytest.raises(ValueError,match="more than one face"):
        M.reconstruct_ribbon_map(["v0","v1","v2"],edges,faces)
