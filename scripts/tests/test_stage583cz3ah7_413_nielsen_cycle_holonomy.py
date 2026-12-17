import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_413_nielsen_cycle_holonomy.py"
SPEC = importlib.util.spec_from_file_location("ah7413", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_fundamental_cycles_have_trivial_exact_nielsen_holonomy():
    result = M.verify()
    assert result["fundamental_cycle_count"] == 11
    assert result["cycles_verified"] == 11
    assert result["all_cycle_compositions_are_identity_on_canonical_basis"]


def test_cycle_certificates_are_closed_and_have_nonzero_edge_steps():
    result = M.verify()
    for certificate in result["cycle_certificates"]:
        assert certificate["vertices"][0] == certificate["vertices"][-1]
        assert len(certificate["edge_steps"]) >= 3
        assert certificate["total_nielsen_moves"] > 0
        assert certificate["returns_exactly_to_initial_tuple"]
