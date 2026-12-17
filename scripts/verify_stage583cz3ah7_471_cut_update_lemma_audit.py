#!/usr/bin/env python3
"""AH.7.471: verify the cut-update lemma on the two active secondary exchanges."""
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
AH470 = _load("ah7470", "verify_stage583cz3ah7_470_cut_exchange_structure.py")
AH466 = AH468.AH466
AH456 = AH466.AH456


def _crosses(edge, side):
    return (edge[0] in side) != (edge[1] in side)


def verify():
    vertices, weights, _, _ = AH456._baseline()
    events = AH468.verify()["events"]
    cut_audit = AH470.verify()["events"]
    results = []
    for event, cut in zip(events, cut_audit):
        e = tuple(event["perturbed_edge"])
        f = tuple(event["left_only_edges"][0])
        g = tuple(event["right_only_edges"][0])
        old_tree = {tuple(x) for x in event["left_tree"]}
        new_tree = {tuple(x) for x in event["right_tree"]}
        old_parts = [set(x) for x in cut["left_partition"]]
        new_parts = [set(x) for x in cut["right_partition"]]
        old_side = old_parts[0]
        old_other = old_parts[1]
        # Identify the old component containing f and split it after deleting f.
        f_side = old_side if f[0] in old_side else old_other
        other_side = old_other if f_side is old_side else old_side
        adj = {v: [] for v in vertices}
        for a, b in old_tree:
            if (a, b) != e and (a, b) != f:
                adj[a].append(b)
                adj[b].append(a)
        comps, seen = [], set()
        for start in vertices:
            if start in seen:
                continue
            stack, comp = [start], set()
            seen.add(start)
            while stack:
                v = stack.pop()
                comp.add(v)
                for u in adj[v]:
                    if u not in seen:
                        seen.add(u)
                        stack.append(u)
            comps.append(comp)
        if len(comps) != 3:
            raise AssertionError("Deleting e and f from T must create three components")
        # The entering edge must connect one fragment of the f-side to the other old side.
        g_ends = [g[0], g[1]]
        g_old_cross = _crosses(g, old_side)
        f_new_cross = any(_crosses(f, p) for p in new_parts)
        # New isolated component is the old f-side fragment not incident to g.
        g_side_endpoint = next(v for v in g_ends if v in f_side)
        g_fragment = next(comp for comp in comps if g_side_endpoint in comp)
        isolated = next(comp for comp in comps if comp is not g_fragment and comp.isdisjoint(other_side))
        new_partition_has_isolated = any(isolated == part for part in new_parts)
        # Remove exchanged edges from both chord-boundary counts; compare remaining chords.
        old_cut_chords = set(map(tuple, cut["left_cut_chords"]))
        new_cut_chords = set(map(tuple, cut["right_cut_chords"]))
        old_remainder = old_cut_chords - {g}
        new_remainder = new_cut_chords - {f}
        old_slope = int(event["left_sensitivity_slope"])
        new_slope = int(event["right_sensitivity_slope"])
        formula_drop = len(old_remainder) - len(new_remainder)
        results.append({
            "perturbed_edge": list(e),
            "delta": event["delta"],
            "leaving_edge": list(f),
            "entering_edge": list(g),
            "entering_edge_crosses_old_cut": g_old_cross,
            "leaving_edge_crosses_new_cut": f_new_cross,
            "new_cut_contains_isolated_component": new_partition_has_isolated,
            "old_slope": old_slope,
            "new_slope": new_slope,
            "observed_slope_drop": old_slope - new_slope,
            "other_chord_boundary_drop": formula_drop,
            "update_formula_verified": formula_drop == old_slope - new_slope,
        })
    return {
        "event_count": len(results),
        "events": results,
        "all_exchange_cut_conditions_verified": all(
            r["entering_edge_crosses_old_cut"]
            and r["leaving_edge_crosses_new_cut"]
            and r["new_cut_contains_isolated_component"]
            and r["update_formula_verified"]
            for r in results
        ),
        "interpretation_limit": "The cut-update lemma concerns spanning-tree basis exchanges in the auxiliary graph; it is not a knot or link invariant.",
    }


if __name__ == "__main__":
    result = verify()
    print(json.dumps(result, sort_keys=True))
