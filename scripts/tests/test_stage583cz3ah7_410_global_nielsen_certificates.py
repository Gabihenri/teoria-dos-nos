import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_410_global_nielsen_certificates.py"
SPEC = importlib.util.spec_from_file_location("ah7410", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_eighteen_transitions_have_forward_and_inverse_certificates():
    result = M.verify()
    assert result["transition_count"] == 18
    assert result["certificates_verified"] == 18
    assert result["all_forward_replays_verified"]
    assert result["all_inverse_replays_verified"]


def test_certificate_sources_and_path_bound():
    result = M.verify()
    assert sum(x["certificate_source"] == "AH.407" for x in result["certificates"]) == 16
    assert sum(x["certificate_source"] == "AH.409" for x in result["certificates"]) == 2
    assert result["maximum_path_length"] <= 6
