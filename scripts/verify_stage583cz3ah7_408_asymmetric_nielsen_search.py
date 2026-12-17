#!/usr/bin/env python3
"""AH.7.408: asymmetric bounded Nielsen search for the two unresolved AH.7.407 cases."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7407", HERE / "verify_stage583cz3ah7_407_bounded_nielsen_search.py"
)
AH407 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH407)


def verify(source_depth=2, target_depth=3):
    base = AH407.AH406.verify()
    unresolved = {(1, 5), (5, 6)}
    results = []
    for item in base["transitions"]:
        pair = (item["source_tree_index"], item["target_tree_index"])
        if pair not in unresolved:
            continue
        source = [tuple(w) for w in item["candidate_words"]]
        target = [tuple(w) for w in item["target_words"]]
        left = AH407._bfs_ball(source, source_depth)
        right = AH407._bfs_ball(target, target_depth)
        common = set(left).intersection(right)
        path = None
        if common:
            meeting = min(common, key=lambda state: (
                len(AH407._path_from_ball(left, state))
                + len(AH407._path_from_ball(right, state)), state
            ))
            left_path = AH407._path_from_ball(left, meeting)
            right_path = AH407._path_from_ball(right, meeting)
            inverse_right = []
            for op in reversed(right_path):
                inverse = dict(op)
                if op["kind"] in ("left_multiply", "right_multiply"):
                    inverse["power"] = -op["power"]
                inverse_right.append(inverse)
            path = left_path + inverse_right
            state = AH407._key(source)
            for operation in path:
                state = AH407._apply_move(state, operation)
            if state != AH407._key(target):
                raise AssertionError("reconstructed path failed exact replay")
        results.append({
            "source_tree_index": pair[0],
            "target_tree_index": pair[1],
            "source_depth": source_depth,
            "target_depth": target_depth,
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
        "paths_found": sum(r["path_found"] for r in results),
        "source_depth": source_depth,
        "target_depth": target_depth,
        "results": results,
        "interpretation": (
            "A path is a finite explicit certificate. Failure to find one within "
            "source depth 2 and target depth 3 is not a proof of non-equivalence."
        ),
    }


if __name__ == "__main__":
    print(verify())
