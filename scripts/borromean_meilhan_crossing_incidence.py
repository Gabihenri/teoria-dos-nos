#!/usr/bin/env python3
"""Exact incidence-level encoding of Meilhan's Borromean Wirtinger diagram.

This is not a planar Gauss code: it records the six crossing relations,
component membership, directed under-arc transitions and over-arcs.  The
diagram's planar embedding and cyclic order of all crossing encounters along
over-arcs are not reconstructed here.
"""
from collections import Counter

# Convention: outgoing = over * incoming * over^{-1} has sign +1;
# outgoing = over^{-1} * incoming * over has sign -1.
CROSSINGS = (
    {"id": "C1", "component": 1, "under_in": "m1", "under_out": "n1",
     "over": "m3", "conjugation_epsilon": +1},
    {"id": "C2", "component": 2, "under_in": "m2", "under_out": "n2",
     "over": "m1", "conjugation_epsilon": +1},
    {"id": "C3", "component": 3, "under_in": "m3", "under_out": "n3",
     "over": "m2", "conjugation_epsilon": +1},
    {"id": "C4", "component": 2, "under_in": "n2", "under_out": "m2",
     "over": "n1", "conjugation_epsilon": -1},
    {"id": "C5", "component": 3, "under_in": "n3", "under_out": "m3",
     "over": "n2", "conjugation_epsilon": -1},
    {"id": "C6", "component": 1, "under_in": "n1", "under_out": "m1",
     "over": "n3", "conjugation_epsilon": -1},
)

COMPONENT_ARCS = {
    1: {"m1", "n1"},
    2: {"m2", "n2"},
    3: {"m3", "n3"},
}
EXPECTED_TRANSITIONS = {
    1: [("m1", "n1"), ("n1", "m1")],
    2: [("m2", "n2"), ("n2", "m2")],
    3: [("m3", "n3"), ("n3", "m3")],
}

def main():
    assert len(CROSSINGS) == 6
    assert len({c["id"] for c in CROSSINGS}) == 6
    assert {c["conjugation_epsilon"] for c in CROSSINGS} == {-1, +1}

    transitions = {i: [] for i in COMPONENT_ARCS}
    under_in = Counter()
    under_out = Counter()
    over = Counter()
    for c in CROSSINGS:
        assert c["under_in"] in COMPONENT_ARCS[c["component"]]
        assert c["under_out"] in COMPONENT_ARCS[c["component"]]
        assert c["over"] not in COMPONENT_ARCS[c["component"]]
        transitions[c["component"]].append((c["under_in"], c["under_out"]))
        under_in[c["under_in"]] += 1
        under_out[c["under_out"]] += 1
        over[c["over"]] += 1

    for i in COMPONENT_ARCS:
        assert sorted(transitions[i]) == sorted(EXPECTED_TRANSITIONS[i])
        # The two directed transitions form one connected 2-arc cycle.
        assert set(sum(([a, b] for a, b in transitions[i]), [])) == COMPONENT_ARCS[i]

    all_arcs = set().union(*COMPONENT_ARCS.values())
    assert set(under_in) == all_arcs and all(v == 1 for v in under_in.values())
    assert set(under_out) == all_arcs and all(v == 1 for v in under_out.values())
    assert set(over) == all_arcs and all(v == 1 for v in over.values())

    # Reconstruct the six conjugation equations exactly from the table.
    equations = {
        c["id"]: (
            f'{c["under_out"]} = '
            + (f'{c["over"]} {c["under_in"]} {c["over"]}^-1'
               if c["conjugation_epsilon"] == 1 else
               f'{c["over"]}^-1 {c["under_in"]} {c["over"]}')
        )
        for c in CROSSINGS
    }
    expected = {
        "C1": "n1 = m3 m1 m3^-1",
        "C2": "n2 = m1 m2 m1^-1",
        "C3": "n3 = m2 m3 m2^-1",
        "C4": "m2 = n1^-1 n2 n1",
        "C5": "m3 = n2^-1 n3 n2",
        "C6": "m1 = n3^-1 n1 n3",
    }
    assert equations == expected

    print("Six crossing incidences reconstructed from the six Wirtinger relations: PASS")
    print("Three directed component cycles (m_i -> n_i -> m_i): PASS")
    print("Each of six arc labels occurs once as under-in, under-out, and over-arc: PASS")
    print("Conjugation exponents (+,+,+,-,-,-) agree with the recorded equations: PASS")
    print("Scope: incidence-level Wirtinger encoding; no planar Gauss code or cross-diagram isotopy claimed.")

if __name__ == "__main__":
    main()
