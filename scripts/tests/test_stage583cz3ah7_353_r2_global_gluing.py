import importlib.util
from pathlib import Path
import pytest
P=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_353_r2_global_gluing.py"
S=importlib.util.spec_from_file_location("ah7353",P); M=importlib.util.module_from_spec(S); S.loader.exec_module(M)

def test_planar_euler_on_both_maps():
 r=M.verify()
 assert r["before"]["euler"]==r["before"]["2C"]
 assert r["after"]["euler"]==r["after"]["2C"]

def test_two_strand_components_preserved():
 r=M.verify()
 assert r["before"]["strand_components"]==r["after"]["strand_components"]==2

def test_projection_components_change_two_to_one():
 r=M.verify()
 assert (r["before"]["projection_components"],r["after"]["projection_components"])==(2,1)

def test_four_face_boundary_cycles_preserved():
 r=M.verify()
 assert r["before"]["F_boundary_cycles"]==r["after"]["F_boundary_cycles"]==4

def test_corrupt_rotation_is_rejected():
 m=M.after_map(); m["rotations"][1]=[2,3,7,6]
 with pytest.raises(ValueError): M.validate(m)

def test_scope_is_explicit():
 assert "no general" in M.verify()["scope"]
