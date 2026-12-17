import importlib.util
from pathlib import Path
import pytest

PATH=Path(__file__).resolve().parents[1]/"verify_stage583cz3ah7_364_ribbon_boundary_gluing_certificate.py"
SPEC=importlib.util.spec_from_file_location("ah7364",PATH)
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)


def test_correspondence_reverses_cyclic_order():
    pairs=M.reverse_cyclic_match(("a","b","c","d"),("w","x","y","z"),offset=1)
    assert pairs == (("a","x"),("b","w"),("c","z"),("d","y"))


def test_annulus_glued_to_annulus():
    r=M.fixtures()["annulus_plus_annulus"]
    assert (r["predicted_genus"],r["predicted_boundary_components"],r["predicted_euler_characteristic"])==(0,2,0)


def test_punctured_torus_glued_to_disk_closes_torus():
    r=M.fixtures()["once_punctured_torus_plus_disk"]
    assert (r["predicted_genus"],r["predicted_boundary_components"],r["predicted_euler_characteristic"])==(1,0,0)


def test_pair_of_pants_gluing():
    r=M.fixtures()["pair_of_pants_plus_pair_of_pants"]
    assert (r["predicted_genus"],r["predicted_boundary_components"],r["predicted_euler_characteristic"])==(0,4,-2)


def test_unequal_cycle_lengths_rejected_until_subdivision():
    with pytest.raises(ValueError,match="common subdivision"):
        M.reverse_cyclic_match(("a","b"),("x","y","z"))


def test_bad_offset_rejected():
    with pytest.raises(ValueError):
        M.reverse_cyclic_match(("a","b"),("x","y"),offset=2)


def test_invalid_surface_parameters_rejected():
    with pytest.raises(ValueError):
        M.certify_gluing((-1,1),(0,1),("a",),("b",))


def test_repeated_boundary_state_rejected():
    with pytest.raises(ValueError):
        M.reverse_cyclic_match(("a","a"),("x","y"))
