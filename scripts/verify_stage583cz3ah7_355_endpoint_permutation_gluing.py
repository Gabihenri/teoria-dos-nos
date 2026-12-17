#!/usr/bin/env python3
"""AH.7.355: n-strand boundary gluing via endpoint permutations.

This composes labelled open strand paths with an exterior endpoint matching.
It computes the resulting closed-component count as permutation cycles.
It is not a rotation-system surgery or a Reidemeister recognizer.
"""


def validate_patch(patch):
    strands = patch["strands"]
    if not strands:
        raise ValueError("patch must contain at least one strand")
    starts, ends, event_owner = set(), set(), {}
    for name, path in strands.items():
        if len(path) < 2 or len(path) != len(set(path)):
            raise ValueError(f"strand {name} must be a simple labelled path")
        if path[0] in starts or path[-1] in ends:
            raise ValueError("boundary endpoint labels must be unique")
        starts.add(path[0])
        ends.add(path[-1])
        for event in path[1:-1]:
            event_owner.setdefault(event, []).append(name)
    crossings = patch.get("crossings", {})
    over = patch.get("over", {})
    if set(event_owner) != set(crossings) or set(crossings) != set(over):
        raise ValueError("crossing, path-event and over/under keys must coincide")
    for x, owners in event_owner.items():
        pair = tuple(crossings[x])
        if len(owners) != 2 or len(pair) != 2 or set(pair) != set(owners):
            raise ValueError("each crossing must occur once on exactly two distinct strands")
        if over[x] not in pair:
            raise ValueError("over-strand must be incident at its crossing")
    return starts, ends


def compose_boundary(patch, exterior_arcs):
    starts, ends = validate_patch(patch)
    arcs = [tuple(a) for a in exterior_arcs]
    if len(arcs) != len(starts):
        raise ValueError("exterior must contain one arc per strand")
    if any(len(a) != 2 for a in arcs):
        raise ValueError("each exterior arc must join one end to one start")
    if {a[0] for a in arcs} != ends or {a[1] for a in arcs} != starts:
        raise ValueError("exterior arcs must bijectively pair all ends to all starts")
    successor = {}
    for name, path in patch["strands"].items():
        successor[path[-1]] = path[0]
    arc_map = {end: start for end, start in arcs}
    strand_by_start = {path[0]: name for name, path in patch["strands"].items()}
    permutation = {
        name: strand_by_start[arc_map[path[-1]]]
        for name, path in patch["strands"].items()
    }
    unseen = set(permutation)
    cycles = []
    while unseen:
        first = min(unseen)
        current = first
        cycle = []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = permutation[current]
        if current != first:
            raise ValueError("endpoint matching does not induce disjoint permutation cycles")
        cycles.append(tuple(cycle))
    closed = []
    for cycle in cycles:
        closed.append({
            "strands": list(cycle),
            "path": [patch["strands"][name] for name in cycle],
            "exterior_arcs": [
                list((patch["strands"][name][-1],
                      patch["strands"][permutation[name]][0]))
                for name in cycle
            ],
        })
    return {
        "strand_successor_permutation": permutation,
        "component_cycles": [list(c) for c in cycles],
        "closed_components": closed,
        "component_count": len(cycles),
        "crossing_count": len(patch.get("crossings", {})),
    }


def verify():
    patch = {
        "strands": {
            "A": ["A0", "X", "A1"],
            "B": ["B0", "X", "B1"],
            "C": ["C0", "C1"],
        },
        "crossings": {"X": ("A", "B")},
        "over": {"X": "A"},
    }
    identity = compose_boundary(patch, [
        ("A1", "A0"), ("B1", "B0"), ("C1", "C0")
    ])
    transposition = compose_boundary(patch, [
        ("A1", "B0"), ("B1", "A0"), ("C1", "C0")
    ])
    three_cycle = compose_boundary(patch, [
        ("A1", "B0"), ("B1", "C0"), ("C1", "A0")
    ])
    assert identity["component_count"] == 3
    assert transposition["component_count"] == 2
    assert three_cycle["component_count"] == 1
    assert identity["crossing_count"] == transposition["crossing_count"] == 1
    return {
        "identity_matching_components": identity["component_cycles"],
        "transposition_matching_components": transposition["component_cycles"],
        "three_cycle_matching_components": three_cycle["component_cycles"],
        "preserved": ["all labelled strand paths", "crossing incidence", "over/under data"],
        "scope": "General endpoint-permutation composition for labelled open strand paths; not rotation-system surgery, face reconstruction or a general Reidemeister recognizer.",
    }


if __name__ == "__main__":
    print(verify())
