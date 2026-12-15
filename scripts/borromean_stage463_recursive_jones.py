#!/usr/bin/env python3
"""Stage 463: recursive Kauffman state expansion and exact comparison."""
from __future__ import annotations
from itertools import product
import json
from pathlib import Path
import sympy as sp

from borromean_stage460_jones_state_sum import (
    A, DELTA, state_components, crossing_terms,
    bracket_closed_braid, jones_closed_braid
)

ROOT = Path(__file__).resolve().parents[1]


def recursive_bracket(strands: int, word):
    """Expand one crossing at a time; each leaf is a complete smoothing state."""
    if strands < 1:
        raise ValueError("A braid must have at least one strand")
    for generator, sign in word:
        if not 0 <= generator < strands - 1:
            raise ValueError("Generator index outside braid width")
        if sign not in (-1, 1):
            raise ValueError("Crossing signs must be +/-1")

    stats = {"internal_nodes": 0, "leaves": 0}

    def visit(index: int, choices: tuple[str, ...], coefficient):
        if index == len(word):
            stats["leaves"] += 1
            circles = state_components(strands, word, choices)
            return sp.expand(coefficient * DELTA ** (circles - 1))
        stats["internal_nodes"] += 1
        total = sp.Integer(0)
        for weight, smoothing in crossing_terms(word[index][1]):
            total += visit(index + 1, choices + (smoothing,), coefficient * weight)
        return total

    value = sp.factor(visit(0, (), sp.Integer(1)))
    return value, stats


def all_words(strands: int, max_length: int):
    alphabet = tuple((i, sign) for i in range(strands - 1) for sign in (1, -1))
    yield ()
    for length in range(1, max_length + 1):
        yield from product(alphabet, repeat=length)


def main():
    exact_comparisons = 0
    leaf_count = 0
    internal_count = 0
    for strands, max_length in ((2, 5), (3, 3)):
        for word in all_words(strands, max_length):
            recursive, stats = recursive_bracket(strands, word)
            iterative = bracket_closed_braid(strands, word)
            assert sp.factor(recursive - iterative) == 0, {
                "strands": strands, "word": word,
                "recursive": recursive, "iterative": iterative
            }
            exact_comparisons += 1
            leaf_count += stats["leaves"]
            internal_count += stats["internal_nodes"]

    q = sp.symbols("q")
    examples = {
        "unknot": jones_closed_braid(1, ())[1],
        "positive_Hopf": jones_closed_braid(2, ((0, 1), (0, 1)))[1],
        "positive_trefoil": jones_closed_braid(2, ((0, 1),) * 3)[1],
        "mirror_trefoil": jones_closed_braid(2, ((0, -1),) * 3)[1],
    }
    expected = {
        "unknot": sp.Integer(1),
        "positive_Hopf": -q**sp.Rational(1, 2) - q**sp.Rational(5, 2),
        "positive_trefoil": q + q**3 - q**4,
        "mirror_trefoil": q**-1 + q**-3 - q**-4,
    }
    checks = {
        f"{name}_known_Jones": sp.factor(examples[name] - expected[name]) == 0
        for name in examples
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 463,
        "status": "recursive_skein_expansion_exact_checks_passed",
        "method": "recursive Kauffman bracket expansion by crossing smoothings",
        "recurrence": "F(word_prefix)=sum_{smoothing in {I,E}} weight(sign,smoothing)*F(next_prefix); leaf=delta^(number_of_closure_components-1)",
        "termination_measure": "remaining unprocessed crossings m-index, strictly decreases by one at every recursive call",
        "complexity": {
            "leaves_per_word": "2^m",
            "internal_nodes_per_word": "2^m-1",
            "comparisons": exact_comparisons,
            "aggregate_leaves": leaf_count,
            "aggregate_internal_nodes": internal_count
        },
        "enumeration": {"2_strands_max_length": 5, "3_strands_max_length": 3},
        "known_examples": {name: str(value) for name, value in examples.items()},
        "checks": checks,
        "scope": [
            "This is a recursive evaluation of the Kauffman state sum, not a general crossing-change solver for arbitrary planar diagrams.",
            "The recursion is mathematically equivalent to the iterative state enumeration; it does not improve the worst-case exponential complexity.",
            "A general skein-tree implementation would require a planar diagram representation and canonical handling of the smoothed links."
        ],
        "verifier": "scripts/borromean_stage463_recursive_jones.py"
    }
    (ROOT / "certificados/borromean_stage463_recursive_jones.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    print(f"recursive_vs_iterative_exact_comparisons: {exact_comparisons} PASS")
    print(f"aggregate_leaves: {leaf_count}")
    print(f"aggregate_internal_nodes: {internal_count}")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 463: PASS")


if __name__ == "__main__":
    main()
