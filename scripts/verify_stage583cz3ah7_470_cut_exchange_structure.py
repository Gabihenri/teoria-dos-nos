#!/usr/bin/env python3
"""AH.7.470: derive secondary slope changes from fundamental-cut exchanges."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH468 = _load("ah7468", "verify_stage583cz3ah7_468_basis_exchange_cut_sensitivity.py")
AH466 = AH468.AH466
AH456 = AH466.AH456


def _partition(vertices, tree, edge):
    adjacency = {v: [] for v in vertices}
    for a, b in tree:
        if (a, b) != edge:
            adjacency[a].append(b)
            adjacency[b].append(a)
    seen, parts = set(), []
    for start in vertices:
        if start in seen:
            continue
        stack, part = [start], set()
        seen.add(start)
        while stack:
            v = stack.pop()
            part.add(v)
            for u in adjacency[v]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        parts.append(part)
    if len(parts) != 2:
        raise AssertionError("Removing the retained perturbed edge must yield two components")
    # Canonicalize as sorted tuples, independent of component discovery order.
    return tuple(sorted((tuple(sorted(p)) for p in parts)))


def _crossing_edges(weights, partition):
    left, right = map(set, partition)
    return {
        edge for edge in weights
        if (edge[0] in left) != (edge[1] in left)
    }


def _edge_list(edges):
    return [list(e) for e in sorted(edges)]


def verify():
    vertices, weights, _, _ = AH456._baseline()
    envelope = AH468.verify()
    events = []
    for row in envelope["events"]:
        edge = tuple(row["perturbed_edge"])
        left_tree = {tuple(e) for e in row["left_tree"]}
        right_tree = {tuple(e) for e in row["right_tree"]}
        left_partition = _partition(vertices, left_tree, edge)
        right_partition = _partition(vertices, right_tree, edge)
        left_crossing = _crossing_edges(weights, left_partition)
        right_crossing = _crossing_edges(weights, right_partition)
        left_chords = left_crossing - left_tree
        right_chords = right_crossing - right_tree
        leaving = left_tree - right_tree
        entering = right_tree - left_tree
        if len(leaving) != 1 or len(entering) != 1:
            raise AssertionError("Expected a one-edge basis exchange")
        f = next(iter(leaving))
        g = next(iter(entering))
        # A retained e and one-edge exchange imply the old/new cut partitions
        # can be compared directly; record the vertices whose side changes.
        old_side = set(left_partition[0])
        new_side = set(right_partition[0])
        moved = old_side ^ new_side
        # The actual cut-boundary chord count is the active slope.
        left_slope = int(row["left_sensitivity_slope"])
        right_slope = int(row["right_sensitivity_slope"])
        if len(left_chords) != left_slope or len(right_chords) != right_slope:
            raise AssertionError("Cut-boundary chord count does not reproduce active slope")
        events.append({
            "perturbed_edge": list(edge),
            "delta": row["delta"],
            "leaving_edge": list(f),
            "entering_edge": list(g),
            "left_partition": [list(p) for p in left_partition],
            "right_partition": [list(p) for p in right_partition],
            "vertices_changing_side_under_canonical_partition": sorted(moved),
            "left_cut_edges": _edge_list(left_crossing),
            "right_cut_edges": _edge_list(right_crossing),
            "left_cut_chords": _edge_list(left_chords),
            "right_cut_chords": _edge_list(right_chords),
            "left_slope": left_slope,
            "right_slope": right_slope,
            "slope_drop": left_slope - right_slope,
            "cut_chord_drop": len(left_chords) - len(right_chords),
            "cut_partition_unchanged": left_partition == right_partition,
            "exchange_edges_cross_old_cut": {
                "leaving": f in left_crossing,
                "entering": g in left_crossing,
            },
            "exchange_edges_cross_new_cut": {
                "leaving": f in right_crossing,
                "entering": g in right_crossing,
            },
        })
    return {
        "edge_count": len(weights),
        "event_count": len(events),
        "events": events,
        "all_slope_drops_equal_cut_chord_drops": all(
            e["slope_drop"] == e["cut_chord_drop"] for e in events
        ),
        "interpretation_limit": "This is a combinatorial identity about spanning-tree fundamental cuts in the auxiliary graph, not a knot or link invariant.",
    }


if __name__ == "__main__":
    result = verify()
    print(json.dumps(result, sort_keys=True))
