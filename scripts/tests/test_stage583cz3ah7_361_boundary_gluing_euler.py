import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_361_boundary_gluing_euler.py"
SPEC=importlib.util.spec_from_file_location("ah7361",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


@pytest.mark.parametrize("g1,g2,b1,b2",[
    (0,0,1,1),(0,2,1,3),(3,4,2,2),(1,0,4,1),(4,4,3,2)
])
def test_single_boundary_pair_genus_additivity(g1,g2,b1,b2):
    r=M.glue_along_boundary(M.Surface(g1,b1),M.Surface(g2,b2),1)
    assert r["genus"]==g1+g2
    assert r["boundary_components"]==b1+b2-2


def test_euler_characteristic_adds_along_circle():
    a,b=M.Surface(2,3),M.Surface(4,2)
    r=M.glue_along_boundary(a,b,1)
    assert r["euler_characteristic"]==a.euler_characteristic+b.euler_characteristic


def test_invalid_surface_rejected():
    with pytest.raises(ValueError): M.Surface(-1,1)
    with pytest.raises(ValueError): M.Surface(0,0)


def test_full_parameter_grid():
    assert M.verify()["tested_parameter_combinations"]==400


def test_ah7360_scope_is_corrected():
    assert "does not implement gluing" in M.verify()["ah7360_scope_correction"]
