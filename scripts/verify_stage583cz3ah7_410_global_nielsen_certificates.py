#!/usr/bin/env python3
"""AH.7.410: aggregate verification of all 18 explicit Nielsen transition certificates."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH407 = _load("ah7407", "verify_stage583cz3ah7_407_bounded_nielsen_search.py")
AH409 = _load("ah7409", "verify_stage583cz3ah7_409_symmetric_depth3_nielsen_search.py")
AH406 = AH407.AH406


def _inverse_operation(operation):
    inverse = dict(operation)
    if operation["kind"] in ("left_multiply", "right_multiply"):
        inverse["power"] = -operation["power"]
    return inverse


def verify():
    base = AH406.verify()
    first_pass = AH407.verify(depth_each_side=2)
    residual_pass = AH409.verify(depth_each_side=3)
    residual = {
        (x["source_tree_index"], x["target_tree_index"]): x
        for x in residual_pass["results"]
    }
    first = {
        (x["source_tree_index"], x["target_tree_index"]): x
        for x in first_pass["transitions"]
    }
    certificates = []
    for item in base["transitions"]:
        pair = (item["source_tree_index"], item["target_tree_index"])
        candidate = first[pair]
        if candidate["path_found"]:
            path = candidate["path"]
            origin = "AH.407"
        else:
            fallback = residual.get(pair)
            if fallback is None or not fallback["path_found"]:
                raise AssertionError(f"missing certificate for transition {pair}")
            path = fallback["path"]
            origin = "AH.409"
        source = AH407._key(item["candidate_words"])
        target = AH407._key(item["target_words"])
        state = source
        for operation in path:
            state = AH407._apply_move(state, operation)
        if state != target:
            raise AssertionError(f"forward replay failed for transition {pair}")
        reverse_state = target
        for operation in reversed(path):
            reverse_state = AH407._apply_move(
                reverse_state, _inverse_operation(operation)
            )
        if reverse_state != source:
            raise AssertionError(f"inverse replay failed for transition {pair}")
        certificates.append({
            "source_tree_index": pair[0],
            "target_tree_index": pair[1],
            "certificate_source": origin,
            "move_count": len(path),
            "forward_replay": True,
            "inverse_replay": True,
            "path": path,
        })
    return {
        "transition_count": len(certificates),
        "certificates_verified": len(certificates),
        "all_forward_replays_verified": all(x["forward_replay"] for x in certificates),
        "all_inverse_replays_verified": all(x["inverse_replay"] for x in certificates),
        "maximum_path_length": max(x["move_count"] for x in certificates),
        "total_nielsen_moves": sum(x["move_count"] for x in certificates),
        "certificates": certificates,
        "interpretation": (
            "For the 18 specific directed transitions supplied by AH.406, each listed "
            "tuple is connected to its target by a replay-verified sequence of elementary "
            "Nielsen moves, and the inverse sequence returns exactly to the source. "
            "This certifies these transitions; it does not by itself prove claims about "
            "unexamined presentations or geometric identifications."
        ),
    }


if __name__ == "__main__":
    print(verify())
