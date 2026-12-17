import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_407_bounded_nielsen_search.py"
SPEC = importlib.util.spec_from_file_location("ah7407", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_move_generators_preserve_free_basis_by_elementary_nielsen_operations():
    words = [(1,), (2,), (3,), (4,), (5,)]
    generated = list(M._moves(words))
    assert len(generated) == 5 + 20 + 80
    assert all(len(state) == 5 for _, state in generated)


def test_identity_path_is_empty():
    path, left, right = M._bounded_nielsen_path([(1,), (2,)], [(1,), (2,)])
    assert path == []
    assert left == 1
    assert right == 1


def test_found_paths_replay_exactly():
    result = M.verify()
    for item in result["transitions"]:
        if not item["path_found"]:
            continue
        source = next(
            x for x in M.AH406.verify()["transitions"]
            if x["source_tree_index"] == item["source_tree_index"]
            and x["target_tree_index"] == item["target_tree_index"]
        )["candidate_words"]
        target = next(
            x for x in M.AH406.verify()["transitions"]
            if x["source_tree_index"] == item["source_tree_index"]
            and x["target_tree_index"] == item["target_tree_index"]
        )["target_words"]
        state = tuple(tuple(w) for w in source)
        for operation in item["path"]:
            state = M._apply_move(state, operation)
        assert state == tuple(tuple(w) for w in target)


def test_search_reports_all_eighteen_transitions():
    result = M.verify()
    assert result["transition_count"] == 18
    assert result["search_depth_each_side"] == 2
