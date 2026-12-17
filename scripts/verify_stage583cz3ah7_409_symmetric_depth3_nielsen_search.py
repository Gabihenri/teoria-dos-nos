#!/usr/bin/env python3
"""AH.7.409: symmetric depth-three Nielsen search for residual transitions."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7408", HERE / "verify_stage583cz3ah7_408_asymmetric_nielsen_search.py"
)
AH408 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH408)


def verify(depth_each_side=3):
    base = AH408.AH407.AH406.verify()
    residual = {(1, 5), (5, 6)}
    results = []
    for item in base["transitions"]:
        pair = (item["source_tree_index"], item["target_tree_index"])
        if pair not in residual:
            continue
        source = [tuple(w) for w in item["candidate_words"]]
        target = [tuple(w) for w in item["target_words"]]
        left = AH408.AH407._bfs_ball(source, depth_each_side)
        right = AH408.AH407._bfs_ball(target, depth_each_side)
        common = set(left).intersection(right)
        path = None
        if common:
            meeting = min(common, key=lambda state: (
                len(AH408.AH407._path_from_ball(left, state))
                + len(AH408.AH407._path_from_ball(right, state)), state
            ))
            left_path = AH408.AH407._path_from_ball(left, meeting)
            right_path = AH408.AH407._path_from_ball(right, meeting)
            inverse_right = []
            for op in reversed(right_path):
                inverse = dict(op)
                if op["kind"] in ("left_multiply", "right_multiply"):
                    inverse["power"] = -op["power"]
                inverse_right.append(inverse)
            path = left_path + inverse_right
            state = AH408.AH407._key(source)
            for operation in path:
                state = AH408.AH407._apply_move(state, operation)
            if state != AH408.AH407._key(target):
                raise AssertionError("reconstructed Nielsen path failed exact replay")
        results.append({
            "source_tree_index": pair[0],
            "target_tree_index": pair[1],
            "depth_each_side": depth_each_side,
            "path_found": path is not None,
            "path_length": len(path) if path is not None else None,
            "path": path,
            "source_ball_states": len(left),
            "target_ball_states": len(right),
            "exact_replay_verified": path is not None,
        })
        del left, right
    return {
        "cases_examined": len(results),
        "paths_found": sum(x["path_found"] for x in results),
        "depth_each_side": depth_each_side,
        "results": results,
        "scope": (
            "Searches only the two residual transitions with depth three on each side, "
            "so a found path has length at most six. Failure is not a proof of "
            "non-equivalence."
        ),
    }


if __name__ == "__main__":
    print(verify())
