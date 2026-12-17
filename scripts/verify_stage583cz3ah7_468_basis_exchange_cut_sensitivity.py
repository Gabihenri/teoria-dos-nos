#!/usr/bin/env python3
"""AH.7.468: inspect basis exchanges and cut-boundary sensitivity at secondary switches."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH466 = _load("ah7466", "verify_stage583cz3ah7_466_secondary_lower_envelopes.py")
AH456 = AH466.AH456


def _tree_key(edges):
    return tuple(sorted(tuple(sorted(edge)) for edge in edges))


def _components_without_edge(vertices, tree, edge):
    adjacency = {v: [] for v in vertices}
    for a, b in tree:
        if (a, b) == edge:
            continue
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen = set()
    components = []
    for start in vertices:
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        component = set()
        while stack:
            v = stack.pop()
            component.add(v)
            for u in adjacency[v]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        components.append(component)
    if len(components) != 2:
        raise AssertionError("Removing a tree edge must produce exactly two components")
    return components


def _cut_chords(vertices, weights, tree, edge):
    tree_set = set(tree)
    a, b = edge
    components = _components_without_edge(vertices, tree, edge)
    left = components[0]
    # Normalize the side so the endpoint a is always in the first component.
    if a not in left:
        left = components[1]
    right = set(vertices) - left
    chords = [
        chord for chord in sorted(weights)
        if chord not in tree_set and ((chord[0] in left) != (chord[1] in left))
    ]
    return chords


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    by_tree = {_tree_key(r["tree"]): r for r in records}
    envelope = AH466.verify()
    events = []
    for row in envelope["edge_results"]:
        edge = tuple(row["edge"])
        for event in row["left_secondary_switches"] + row["right_secondary_switches"]:
            left_trees = event["left_minimizers"]
            right_trees = event["right_minimizers"]
            if len(left_trees) != 1 or len(right_trees) != 1:
                raise AssertionError("Expected unique minimizer on each open side in this instance")
            left_tree = _tree_key(left_trees[0])
            right_tree = _tree_key(right_trees[0])
            left_set, right_set = set(left_tree), set(right_tree)
            left_only = sorted(left_set - right_set)
            right_only = sorted(right_set - left_set)
            left_record, right_record = by_tree[left_tree], by_tree[right_tree]
            left_chords = _cut_chords(vertices, weights, left_tree, edge)
            right_chords = _cut_chords(vertices, weights, right_tree, edge)
            left_slope = int(left_record["coefficients"][edge])
            right_slope = int(right_record["coefficients"][edge])
            if edge not in left_set or edge not in right_set:
                raise AssertionError("Secondary event must stay within the same primary MST side")
            if left_slope != len(left_chords) or right_slope != len(right_chords):
                raise AssertionError("Sensitivity coefficient disagrees with cut-boundary chord count")
            events.append({
                "perturbed_edge": list(edge),
                "delta": event["delta"],
                "left_tree": [list(e) for e in left_tree],
                "right_tree": [list(e) for e in right_tree],
                "left_only_edges": [list(e) for e in left_only],
                "right_only_edges": [list(e) for e in right_only],
                "exchange_distance": len(left_only),
                "one_edge_basis_exchange": len(left_only) == len(right_only) == 1,
                "perturbed_edge_retained": edge in left_set and edge in right_set,
                "left_cut_chord_count": len(left_chords),
                "right_cut_chord_count": len(right_chords),
                "left_sensitivity_slope": left_slope,
                "right_sensitivity_slope": right_slope,
                "slope_drop": left_slope - right_slope,
                "left_cut_chords": [list(e) for e in left_chords],
                "right_cut_chords": [list(e) for e in right_chords],
            })
    return {
        "vertices": len(vertices),
        "edge_count": len(weights),
        "secondary_event_count": len(events),
        "events": events,
        "all_events_single_edge_basis_exchange": all(e["one_edge_basis_exchange"] for e in events),
        "all_events_retain_perturbed_edge": all(e["perturbed_edge_retained"] for e in events),
        "cut_boundary_formula_verified": True,
        "interpretation_limit": "The exchange and cut-boundary identities concern spanning trees and the secondary sensitivity functional on the auxiliary graph; they are not knot or link invariants.",
    }


if __name__ == "__main__":
    data = verify()
    print(json.dumps(data, sort_keys=True))
    if not data["all_events_single_edge_basis_exchange"] or not data["all_events_retain_perturbed_edge"]:
        raise SystemExit("Unexpected exchange structure")
