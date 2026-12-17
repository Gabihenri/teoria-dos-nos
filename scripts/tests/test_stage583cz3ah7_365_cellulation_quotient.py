import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_365_cellulation_quotient.py"
SPEC=importlib.util.spec_from_file_location("ah7365",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


def test_two_square_disks_glue_to_sphere_cellulation():
    r=M.verify()["square_disk_gluing"]
    assert r=={"vertices":4,"edges":4,"faces":2,"boundary_components":0,"euler_characteristic":2}


def test_reversed_boundary_identification_matches_endpoints():
    a,b=M.square_disk("a"),M.square_disk("b")
    r=M.glue_cellulations(a,b,a["boundary_cycles"][0],b["boundary_cycles"][0])
    assert r["vertices"]==4
    assert len(r["edge_pairs"])==4


def test_unequal_subdivision_rejected():
    a=M.square_disk("a")
    v=["b0","b1","b2"]
    edges={"be0":(v[0],v[1]),"be1":(v[1],v[2]),"be2":(v[2],v[0])}
    cycle=[("be0",1),("be1",1),("be2",1)]
    b={"vertices":v,"edges":edges,"faces":[cycle],"boundary_cycles":[cycle]}
    with pytest.raises(ValueError,match="common subdivision"):
        M.glue_cellulations(a,b,a["boundary_cycles"][0],b["boundary_cycles"][0])


def test_invalid_boundary_cycle_rejected():
    a,b=M.square_disk("a"),M.square_disk("b")
    with pytest.raises(ValueError,match="declared boundary"):
        M.glue_cellulations(a,b,[("ae0",1)],b["boundary_cycles"][0])


def test_nonclosed_boundary_walk_rejected():
    a=M.square_disk("a")
    a["boundary_cycles"]=[[("ae0",1),("ae2",1),("ae1",1)]]
    with pytest.raises(ValueError,match="closed oriented walk"):
        M.validate_surface(a)


def test_face_walk_validation():
    a=M.square_disk("a")
    a["faces"]=[[("ae0",1),("ae2",1),("ae1",1)]]
    with pytest.raises(ValueError,match="closed oriented walk"):
        M.validate_surface(a)


def test_glued_face_boundary_orientation_is_reversed_on_second_patch():
    a,b=M.square_disk("a"),M.square_disk("b")
    r=M.glue_cellulations(a,b,a["boundary_cycles"][0],b["boundary_cycles"][0])
    first=r["face_boundaries"][0]
    second=r["face_boundaries"][1]
    assert [sign for _,sign in first] == [1,1,1,1]
    assert [sign for _,sign in second] == [-1,-1,-1,-1]


def test_overlapping_vertex_identifiers_rejected():
    a=M.square_disk("same")
    b=M.square_disk("same")
    with pytest.raises(ValueError,match="vertex identifiers must be disjoint"):
        M.glue_cellulations(a,b,a["boundary_cycles"][0],b["boundary_cycles"][0])
