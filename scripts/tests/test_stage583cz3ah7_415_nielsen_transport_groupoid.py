import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_415_nielsen_transport_groupoid.py"
SPEC = importlib.util.spec_from_file_location("ah7415", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_all_ordered_pair_transports_and_inverses_are_exact():
    assert RESULT["objects"] == 8
    assert RESULT["ordered_pair_transports"] == 64
    assert RESULT["nonidentity_transports"] == 56
    assert RESULT["forward_and_inverse_transports_verified"] == 64
    assert RESULT["all_pair_transports_exact"]
    assert RESULT["all_inverse_transports_exact"]


def test_all_triple_compositions_agree_with_direct_transport():
    assert RESULT["composition_checks"] == 512
    assert RESULT["all_compositions_match_direct_transport"]
