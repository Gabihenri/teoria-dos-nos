#!/usr/bin/env python3
"""AH.7.413: exact Nielsen holonomy around a fundamental cycle basis."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH411 = _load("ah7411", "verify_stage583cz3ah7_411_nielsen_path_coherence.py")
AH412 = _load("ah7412", "verify_stage583cz3ah7_412_exchange_graph_cycle_basis.py")
AH410 = AH411.AH410
AH407 = AH411.AH407


def _inverse_operation(operation):
    inverse = dict(operation)
    if operation["kind"] in ("left_multiply", "right_multiply"):
        inverse["power"] = -operation["power"]
    return inverse


def _oriented_path(edge, source, target):
    if (source, target) == (
        edge["source_tree_index"], edge["target_tree_index"]
    ):
        return edge["path"]
    if (target, source) == (
        edge["source_tree_index"], edge["target_tree_index"]
    ):
        return [
            _inverse_operation(operation)
            for operation in reversed(edge["path"])
        ]
    raise AssertionError("edge orientation does not match cycle step")


def verify():
    coherence = AH411.verify()
    cycle_data = AH412.verify()
    edge_by_pair = {
        (edge["source_tree_index"], edge["target_tree_index"]): edge
        for edge in coherence["edge_maps"]
    }
    certificates = []
    total_cycle_moves = 0
    maximum_cycle_moves = 0

    for cycle_index, cycle in enumerate(cycle_data["cycles"]):
        vertices = cycle["vertices"]
        if vertices[0] != vertices[-1]:
            raise AssertionError(f"cycle {cycle_index} is not closed")
        first_source, first_target = vertices[0], vertices[1]
        first_pair = (min(first_source, first_target), max(first_source, first_target))
        first_edge = edge_by_pair[first_pair]
        if first_source == first_edge["source_tree_index"]:
            initial = AH407._key(first_edge["source_words"])
        else:
            initial = AH407._key(first_edge["target_words"])
        state = initial
        move_count = 0
        edge_steps = []

        for source, target in zip(vertices, vertices[1:]):
            pair = (min(source, target), max(source, target))
            edge = edge_by_pair.get(pair)
            if edge is None:
                raise AssertionError(f"missing canonical Nielsen map for edge {pair}")
            path = _oriented_path(edge, source, target)
            for operation in path:
                state = AH407._apply_move(state, operation)
            move_count += len(path)
            edge_steps.append({
                "source": source,
                "target": target,
                "direction": "forward" if source < target else "inverse",
                "move_count": len(path),
            })

        if state != initial:
            raise AssertionError(
                f"cycle {cycle_index} has nontrivial Nielsen holonomy: "
                f"initial={initial}, final={state}"
            )
        certificates.append({
            "cycle_index": cycle_index,
            "vertices": vertices,
            "edge_steps": edge_steps,
            "total_nielsen_moves": move_count,
            "returns_exactly_to_initial_tuple": True,
        })
        total_cycle_moves += move_count
        maximum_cycle_moves = max(maximum_cycle_moves, move_count)

    return {
        "fundamental_cycle_count": len(certificates),
        "cycles_verified": len(certificates),
        "all_cycle_compositions_are_identity_on_canonical_basis": all(
            item["returns_exactly_to_initial_tuple"] for item in certificates
        ),
        "total_nielsen_moves_across_cycles": total_cycle_moves,
        "maximum_moves_in_one_cycle": maximum_cycle_moves,
        "cycle_certificates": certificates,
        "interpretation": (
            "For each fundamental cycle of the finite AH.402 exchange graph, the "
            "oriented canonical edge maps from AH.411 are composed, using exact inverse "
            "Nielsen sequences when traversing an edge backwards. The resulting tuple "
            "is compared letter-for-letter with the initial canonical tuple. This "
            "certifies trivial action on the recorded canonical basis for these cycles; "
            "it does not establish a presentation of the full automorphism group or "
            "a topological mapping-class-group theorem."
        ),
    }


if __name__ == "__main__":
    print(verify())
