#!/usr/bin/env python3
"""AH.7.326 exact cycle-closure audit for residual labels."""
import importlib.util
from pathlib import Path

WITNESS = Path(__file__).resolve().parent / "verify_stage583cz3ah7_322_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7322_cycle_base", WITNESS)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def simple_cycles(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    found = set()
    for start in sorted(vertices):
        def visit(path):
            current = path[-1]
            for nxt in sorted(adjacency[current]):
                if nxt == start and len(path) >= 3:
                    if path[1] < path[-1]:
                        found.add(tuple(path + [start]))
                elif nxt > start and nxt not in path:
                    visit(path + [nxt])
        visit([start])
    return tuple(sorted(found, key=lambda cycle: (len(cycle), cycle)))


def cycle_balance(cycle, labels):
    elements = BASE.elements(BASE.GENERATORS[BASE.TOGGLE])
    balances = {}
    for element in elements:
        bit = 1 << (element - 1)
        enters = exits = 0
        sequence = [bool(labels[v] & bit) for v in cycle]
        for before, after in zip(sequence, sequence[1:]):
            if not before and after:
                enters += 1
            elif before and not after:
                exits += 1
        assert sequence[0] == sequence[-1]
        assert enters == exits
        balances[element] = {"entries": enters, "exits": exits}
    return balances


def verify_cycle_closure():
    base = BASE.verify()
    vertices = BASE.ESSENTIAL
    edges = BASE.EDGES
    labels = BASE.LABELS
    cycles = simple_cycles(vertices, edges)
    assert len(cycles) == 3
    assert sorted(len(cycle) - 1 for cycle in cycles) == [4, 4, 6]

    cycle_rows = []
    for cycle in cycles:
        balance = cycle_balance(cycle, labels)
        edge_generators = []
        for a, b in zip(cycle, cycle[1:]):
            delta = a ^ b
            assert delta.bit_count() == 1
            j = delta.bit_length() - 1
            edge_generators.append(j + 1)
            assert ((labels[a] ^ labels[b]) & ~BASE.GENERATORS[j]) == 0
        cycle_rows.append({
            "cycle": list(cycle),
            "length": len(cycle) - 1,
            "edge_generator_indices_1_based": edge_generators,
            "elementwise_entry_exit_balance": balance,
        })

    # Audit the two square faces: toggling j and k in either order
    # produces the same residual at the opposite vertex.
    square_rows = []
    for cycle in cycles:
        if len(cycle) != 5:
            continue
        cycle_vertices = cycle[:-1]
        toggles = [((a ^ b).bit_length() - 1)
                   for a, b in zip(cycle, cycle[1:])]
        distinct = sorted(set(toggles))
        assert len(distinct) == 2
        assert all(toggles.count(j) == 2 for j in distinct)
        corners = set(cycle_vertices)
        bottom_candidates = [
            v for v in corners
            if all(not (v & (1 << j)) for j in distinct)
        ]
        top_candidates = [
            v for v in corners
            if all(v & (1 << j) for j in distinct)
        ]
        assert len(bottom_candidates) == len(top_candidates) == 1
        bottom, top = bottom_candidates[0], top_candidates[0]
        expected = labels[bottom] & ~(
            BASE.GENERATORS[distinct[0]] | BASE.GENERATORS[distinct[1]]
        )
        assert labels[top] == expected
        square_rows.append({
            "bottom_vertex": bottom,
            "top_vertex": top,
            "toggle_indices_1_based": [j + 1 for j in distinct],
            "bottom_label": BASE.elements(labels[bottom]),
            "top_label": BASE.elements(labels[top]),
            "both_paths_agree": True,
        })
    assert len(square_rows) == 2

    return {
        "vertex_count": len(vertices),
        "edge_count": len(edges),
        "cycle_rank": len(edges) - len(vertices) + 1,
        "simple_cycle_count": len(cycles),
        "cycles": cycle_rows,
        "square_path_independence": square_rows,
        "all_cycle_element_entries_equal_exits": True,
        "all_edge_label_changes_supported_by_toggled_generator": True,
        "five_label_witness_preserved": base["distinct_residual_label_count"] == 5,
    }


if __name__ == "__main__":
    print(verify_cycle_closure())
