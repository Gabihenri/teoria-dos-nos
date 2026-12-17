import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_363_ribbon_boundary_cycles.py"
SPEC=importlib.util.spec_from_file_location("ah7363",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


def test_boundary_cycles_are_cycles_of_sigma_alpha():
    r=M.fixtures()["annulus"]
    phi=r["phi"]
    expected={d:r["sigma"][r["alpha"][d]] for d in r["alpha"]}
    assert phi==expected
    assert len(r["boundary_cycles"])==2


def test_single_loop_neighbourhood_is_annulus():
    r=M.fixtures()["annulus"]
    assert (r["vertices"],r["edges"],r["euler_characteristic"],r["boundary_components"],r["genus"])==(1,1,0,2,0)


def test_interlaced_two_loop_bouquet_is_once_punctured_torus():
    r=M.fixtures()["once_punctured_torus"]
    assert (r["euler_characteristic"],r["boundary_components"],r["genus"])==(-1,1,1)


def test_noninterlaced_two_loop_bouquet_is_planar_three_boundary_surface():
    r=M.fixtures()["sphere_with_three_disks_removed"]
    assert (r["euler_characteristic"],r["boundary_components"],r["genus"])==(-1,3,0)


def test_euler_genus_identity_for_every_fixture():
    for r in M.fixtures().values():
        assert r["euler_characteristic"]==2*r["components"]-2*r["genus"]-r["boundary_components"]


def test_invalid_rotation_partition_rejected():
    with pytest.raises(ValueError):
        M.analyze_ribbon_graph([("a","b")],{"v":["a"],"w":["a","b"]})


def test_disjoint_edges_and_rotations_must_match():
    with pytest.raises(ValueError):
        M.analyze_ribbon_graph([("a","b")],{"v":["a","c"]})
