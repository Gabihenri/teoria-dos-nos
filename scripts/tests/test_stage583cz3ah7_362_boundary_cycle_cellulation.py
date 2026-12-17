import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_362_boundary_cycle_cellulation.py"
SPEC=importlib.util.spec_from_file_location("ah7362",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


def test_disk_boundary_gluing_produces_sphere():
    r=M.verify()["disk_plus_disk"]
    assert (r["chi"],r["genus"],r["boundary_components"])==(2,0,0)
    assert (r["vertices"],r["edges"],r["faces"])==(4,4,2)


def test_orientation_reversing_pairing_required():
    a=M.disk("A"); b=M.disk("B")
    pairs=[(f"A_b0_e{i}",f"B_b0_e{i}") for i in range(4)]
    with pytest.raises(ValueError):
        M.glue_boundary_cycles(a,0,b,0,pairs)


def test_incomplete_pairing_rejected():
    a=M.disk("A"); b=M.disk("B")
    with pytest.raises(ValueError):
        M.glue_boundary_cycles(a,0,b,0,[("A_b0_e0","B_b0_e3")])


def test_invalid_boundary_cycle_rejected():
    with pytest.raises(ValueError):
        M.SurfaceCellulation(frozenset({"v0","v1","v2"}),frozenset({"e0","e1","e2"}),1,
            ((M.BoundaryEdge("e0","v0","v1"),M.BoundaryEdge("e1","v2","v0"),M.BoundaryEdge("e2","v1","v2")),))


def test_euler_genus_grid():
    assert M.verify()["parameter_cases"]==144


def test_surface_boundary_cycle_closes():
    s=M.disk("X")
    cycle=s.boundary_cycles[0]
    assert all(cycle[i].end==cycle[(i+1)%len(cycle)].start for i in range(len(cycle)))
