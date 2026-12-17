import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_411_nielsen_path_coherence.py"
SPEC = importlib.util.spec_from_file_location("ah7411", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_composable_paths_are_exact_and_coherent():
    result = M.verify()
    assert result["directed_edges"] == 18
    assert result["composed_paths_examined"] > result["directed_edges"]
    assert result["all_routes_agree_exactly"]


def test_multiple_routes_are_compared():
    result = M.verify()
    assert result["pairs_with_multiple_routes"] > 0
    assert all(pair["unique_endpoint_tuple"] for pair in result["pairs"])
