#!/usr/bin/env python3
"""AH.7.407: bounded bidirectional search for explicit Nielsen paths."""
import importlib.util
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7407_406", HERE / "verify_stage583cz3ah7_406_candidate_nielsen_lifts.py"
)
AH406 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH406)


def _key(words):
    return tuple(tuple(word) for word in words)


def _moves(words):
    n = len(words)
    for i in range(n):
        changed = list(words)
        changed[i] = AH406._inverse(words[i])
        yield {"kind": "invert", "i": i}, _key(changed)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            changed = list(words)
            changed[i], changed[j] = changed[j], changed[i]
            yield {"kind": "swap", "i": i, "j": j}, _key(changed)
            for sign in (-1, 1):
                changed = list(words)
                changed[i] = AH406._reduce(words[i] + AH406._power(words[j], sign))
                yield {"kind": "right_multiply", "target": i, "source": j, "power": sign}, _key(changed)
                changed = list(words)
                changed[i] = AH406._reduce(AH406._power(words[j], sign) + words[i])
                yield {"kind": "left_multiply", "target": i, "source": j, "power": sign}, _key(changed)


def _apply_move(words, operation):
    result = list(words)
    kind = operation["kind"]
    if kind == "invert":
        i = operation["i"]
        result[i] = AH406._inverse(result[i])
    elif kind == "swap":
        i, j = operation["i"], operation["j"]
        result[i], result[j] = result[j], result[i]
    elif kind == "right_multiply":
        i, j, power = operation["target"], operation["source"], operation["power"]
        result[i] = AH406._reduce(result[i] + AH406._power(result[j], power))
    elif kind == "left_multiply":
        i, j, power = operation["target"], operation["source"], operation["power"]
        result[i] = AH406._reduce(AH406._power(result[j], power) + result[i])
    else:
        raise ValueError(f"unknown Nielsen operation: {kind}")
    return _key(result)


def _bfs_ball(start, depth):
    start = _key(start)
    parents = {start: (None, None)}
    queue = deque([(start, 0)])
    while queue:
        state, level = queue.popleft()
        if level == depth:
            continue
        for operation, nxt in _moves(state):
            if nxt in parents:
                continue
            parents[nxt] = (state, operation)
            queue.append((nxt, level + 1))
    return parents


def _path_from_ball(parents, endpoint):
    path = []
    cursor = endpoint
    while parents[cursor][0] is not None:
        previous, operation = parents[cursor]
        path.append(operation)
        cursor = previous
    return list(reversed(path))


def _bounded_nielsen_path(source, target, depth_each_side=2):
    source_key, target_key = _key(source), _key(target)
    if source_key == target_key:
        return [], 1, 1
    left = _bfs_ball(source_key, depth_each_side)
    if target_key in left:
        return _path_from_ball(left, target_key), len(left), 1
    right = _bfs_ball(target, depth_each_side)
    common = set(left).intersection(right)
    if not common:
        return None, len(left), len(right)
    meeting = min(common, key=lambda state: (
        len(_path_from_ball(left, state)) + len(_path_from_ball(right, state)),
        state,
    ))
    left_path = _path_from_ball(left, meeting)
    # Every Nielsen generator in the move set has its inverse in the same set.
    right_path = _path_from_ball(right, meeting)
    inverse_right = []
    for op in reversed(right_path):
        inverse = dict(op)
        if op["kind"] in ("left_multiply", "right_multiply"):
            inverse["power"] = -op["power"]
        inverse_right.append(inverse)
    return left_path + inverse_right, len(left), len(right)


def verify(depth_each_side=2):
    result = AH406.verify()
    transitions = []
    for item in result["transitions"]:
        source = [tuple(w) for w in item["candidate_words"]]
        target = [tuple(w) for w in item["target_words"]]
        if source == target:
            path, left_size, right_size = [], 1, 1
        else:
            path, left_size, right_size = _bounded_nielsen_path(
                source, target, depth_each_side
            )
        transitions.append({
            "source_tree_index": item["source_tree_index"],
            "target_tree_index": item["target_tree_index"],
            "path_found": path is not None,
            "path_length": len(path) if path is not None else None,
            "path": path,
            "left_states": left_size,
            "right_states": right_size,
            "search_depth_each_side": depth_each_side,
        })
    found = [item for item in transitions if item["path_found"]]
    return {
        "transition_count": len(transitions),
        "search_depth_each_side": depth_each_side,
        "nielsen_paths_found": len(found),
        "all_transitions_certified_within_bound": len(found) == len(transitions),
        "total_explored_states": sum(x["left_states"] + x["right_states"] for x in transitions),
        "transitions": transitions,
        "scope": (
            "A found path is an explicit certificate consisting solely of elementary "
            "Nielsen moves (inversions, swaps, and left/right multiplication by another "
            "generator or its inverse). A missing path means only that no path was found "
            "within the stated bidirectional depth bound; it is not a non-equivalence proof."
        ),
    }


if __name__ == "__main__":
    print(verify())
