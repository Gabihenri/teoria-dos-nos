#!/usr/bin/env python3
"""AH.7.325 exact edge-transition certificate for residual labels."""
import importlib.util
from pathlib import Path

WITNESS = Path(__file__).resolve().parent / "verify_stage583cz3ah7_322_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7322_witness", WITNESS)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def verify_edge_transitions():
    result = MODULE.verify()
    labels = MODULE.LABELS
    generators = MODULE.GENERATORS
    toggle = MODULE.TOGGLE
    rows = []

    for a, b in MODULE.EDGES:
        delta = a ^ b
        assert delta.bit_count() == 1
        j = delta.bit_length() - 1
        assert j != toggle
        assert (a >> toggle) & 1 and (b >> toggle) & 1

        # The vertex without j has the larger residual label; adding j
        # produces the smaller residual label.
        if (a >> j) & 1:
            upper_vertex, lower_vertex = b, a
        else:
            upper_vertex, lower_vertex = a, b

        upper_label = labels[upper_vertex]
        lower_label = labels[lower_vertex]
        generator = generators[j]

        # Adding j to the cover removes exactly B_j from its residual label.
        assert lower_label == (upper_label & ~generator)
        assert (lower_label & ~upper_label) == 0
        assert (upper_label ^ lower_label) == (upper_label & generator)
        rows.append({
            "edge": [a, b],
            "toggled_generator_index_1_based": j + 1,
            "generator": MODULE.elements(generator),
            "upper_label": MODULE.elements(upper_label),
            "lower_label": MODULE.elements(lower_label),
            "removed_part": MODULE.elements(upper_label ^ lower_label),
        })

    return {
        "edge_count": len(rows),
        "all_transitions_exactly_remove_toggled_generator_part": True,
        "transitions": rows,
    }


if __name__ == "__main__":
    print(verify_edge_transitions())
