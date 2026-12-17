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
        assert len({M.dart_tail(d,r["edge_endpoints"]) for d in cyc})==1

