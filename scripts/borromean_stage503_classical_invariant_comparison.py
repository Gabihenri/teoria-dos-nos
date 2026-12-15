#!/usr/bin/env python3
"""Stage 503: exact comparison of classical link signatures on standard examples."""
from __future__ import annotations
from collections import defaultdict
from pathlib import Path
import json
import sympy as sp
from borromean_stage460_jones_state_sum import jones_closed_braid

ROOT = Path(__file__).resolve().parents[1]
q = sp.symbols("q")

def closure_signature(strands, word):
    """Return closure components and linking numbers between actual components."""
    labels = list(range(strands))
    crossing_sums = defaultdict(int)
    for generator, sign in word:
        left, right = labels[generator], labels[generator + 1]
        crossing_sums[tuple(sorted((left, right)))] += sign
        labels[generator], labels[generator + 1] = right, left

    # The permutation labels[position] gives the top strand meeting each
    # bottom position. Its cycles are exactly the components of the closure.
    component_of_strand = {}
    seen = set()
    components = 0
    for start in range(strands):
        if start in seen:
            continue
        component_id = components
        components += 1
        current = start
        while current not in seen:
            seen.add(current)
            component_of_strand[current] = component_id
            current = labels[current]

    component_crossing_sums = defaultdict(int)
    for (strand_a, strand_b), signed_count in crossing_sums.items():
        component_a = component_of_strand[strand_a]
        component_b = component_of_strand[strand_b]
        if component_a == component_b:
            continue
        pair = tuple(sorted((component_a, component_b)))
        component_crossing_sums[pair] += signed_count

    linking = {}
    for i in range(components):
        for j in range(i + 1, components):
            total = component_crossing_sums[(i, j)]
            assert total % 2 == 0, (i, j, total, labels)
            linking[f"{i+1}-{j+1}"] = total // 2
    return components, linking

def mirror(word):
    return tuple((i, -sign) for i, sign in word)

def main():
    examples = {
        "unknot": (1, ()),
        "two_component_unlink": (2, ()),
        "three_component_unlink": (3, ()),
        "positive_Hopf": (2, ((0, 1), (0, 1))),
        "positive_trefoil": (2, ((0, 1),) * 3),
        "Borromean": (3, ((0, 1), (1, -1)) * 3),
    }
    expected = {
        "unknot": sp.Integer(1),
        "two_component_unlink": -(q**sp.Rational(1,2) + q**sp.Rational(-1,2)),
        "three_component_unlink": (q**sp.Rational(1,2) + q**sp.Rational(-1,2))**2,
        "positive_Hopf": -(q**sp.Rational(1,2) + q**sp.Rational(5,2)),
        "positive_trefoil": q + q**3 - q**4,
        "Borromean": -q**3 + 3*q**2 - 2*q + 4 - 2*q**-1 + 3*q**-2 - q**-3,
    }
    records = {}
    for name, (strands, word) in examples.items():
        bracket, value = jones_closed_braid(strands, word)
        components, linking = closure_signature(strands, word)
        assert sp.expand(value - expected[name]) == 0, (name, value, expected[name])
        mirror_value = jones_closed_braid(strands, mirror(word))[1]
        assert sp.simplify(mirror_value - sp.powdenest(value.subs(q, q**-1), force=True)) == 0, (name, value, mirror_value)
        records[name] = {
            "strands": strands,
            "braid_word": [[i, sign] for i, sign in word],
            "closure_components": components,
            "pairwise_linking_numbers": linking,
            "writhe": sum(sign for _, sign in word),
            "bracket": str(bracket),
            "jones_q": str(sp.expand(value)),
            "mirror_jones_q": str(sp.expand(mirror_value)),
            "mirror_substitution_verified": True,
        }
    hopf = jones_closed_braid(2, ((0,1),(0,1)))[1]
    unlink2 = jones_closed_braid(2, ())[1]
    borromean = jones_closed_braid(3, ((0,1),(1,-1))*3)[1]
    unlink3 = jones_closed_braid(3, ())[1]
    checks = {
        "unknot_Jones_is_one": sp.expand(jones_closed_braid(1, ())[1] - 1) == 0,
        "Hopf_and_two_component_unlink_are_distinguished_by_Jones": sp.expand(hopf - unlink2) != 0,
        "Borromean_and_three_component_unlink_are_distinguished_by_Jones": sp.expand(borromean - unlink3) != 0,
        "Hopf_linking_number_is_one": records["positive_Hopf"]["pairwise_linking_numbers"] == {"1-2": 1},
        "Borromean_pairwise_linkings_are_zero": records["Borromean"]["pairwise_linking_numbers"] == {"1-2": 0, "1-3": 0, "2-3": 0},
        "Borromean_has_three_components": records["Borromean"]["closure_components"] == 3,
        "trefoil_has_one_component": records["positive_trefoil"]["closure_components"] == 1,
        "all_mirror_substitutions_verified": all(x["mirror_substitution_verified"] for x in records.values()),
    }
    assert all(checks.values()), checks
    payload = {
        "stage": 503,
        "status": "exact_classical_invariant_comparison_passed",
        "variable": "q=A^(-4)",
        "normalization": "V_L(q)=(-A^3)^(-writhe) <D>, with q=A^(-4)",
        "examples": records,
        "checks": checks,
        "interpretation": [
            "The positive Hopf link and the two-component unlink are distinguished by both linking number and Jones polynomial.",
            "The Borromean link and the three-component unlink have identical pairwise linking numbers (all zero) but different Jones polynomials.",
            "This illustrates why pairwise linking numbers alone do not capture all linking phenomena.",
            "Jones is not a complete invariant; these finite examples do not establish a classification theorem.",
            "Jones values use the Stage 460 closed-braid state-sum engine; this is a synthesis stage, not an independent Jones implementation."
        ],
        "limitations": [
            "Only the listed braid presentations are evaluated.",
            "The verifier does not recognize arbitrary links from diagrams.",
            "Pairwise linking numbers are computed from strand labels in these braid closures.",
            "No novelty or priority claim is made."
        ],
        "verifier": "scripts/borromean_stage503_classical_invariant_comparison.py"
    }
    (ROOT / "certificados/borromean_stage503_classical_invariant_comparison.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for name, ok in checks.items():
        print(f"{name}: {'PASS' if ok else 'FAIL'}")
    print("Stage 503: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
