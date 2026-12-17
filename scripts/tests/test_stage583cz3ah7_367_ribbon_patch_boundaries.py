import importlib.util
from pathlib import Path
import pytest

P=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_367_ribbon_patch_boundaries.py"
spec=importlib.util.spec_from_file_location("ah7367",P)
M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)


def test_disk_patch_has_one_boundary_and_genus_zero():
    r=M.disk_patch()
    assert (r["vertices"],r["edges"],r["boundary_components"],
            r["euler_characteristic"],r["genus"])==(2,1,1,1,0)


def test_annulus_patch_has_two_boundaries_and_genus_zero():
    r=M.annulus_patch()
    assert (r["vertices"],r["edges"],r["boundary_components"],
            r["euler_characteristic"],r["genus"])==(1,1,2,0,0)


def test_boundary_cycles_are_phi_cycles():
    r=M.annulus_patch()
    assert sorted(map(len,r["boundary_cycles"]))==[1,1]
    for cyc in r["boundary_cycles"]:
        assert all(r["phi"][cyc[i]]==cyc[(i+1)%len(cyc)] for i in range(len(cyc)))


def test_alpha_is_fixed_point_free_involution():
    r=M.annulus_patch()
    assert all(r["alpha"][r["alpha"][d]]==d and r["alpha"][d]!=d for d in r["darts"])


def test_disconnected_ribbon_graph_rejected():
    with pytest.raises(ValueError,match="connected"):
        M.analyze_ribbon_patch([("a",),("b",),("c",),("d",)],
                               [("a","b"),("c","d")])


def test_vertex_cycles_must_cover_each_dart_once():
    with pytest.raises(ValueError,match="overlap"):
        M.analyze_ribbon_patch([("a","b"),("b","c")],[("a","b"),("c","d")])


def test_empty_or_invalid_edge_pair_rejected():
    with pytest.raises(ValueError,match="distinct darts"):
        M.analyze_ribbon_patch([("a",)],[("a","a")])
