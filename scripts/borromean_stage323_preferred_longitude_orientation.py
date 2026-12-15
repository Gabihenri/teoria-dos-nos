#!/usr/bin/env python3
"""Stage 323: compare Stage 322 cusp-oriented words with Meilhan's preferred words.

All comparisons are exact in the free group on m1,m2,m3. The Stage 322 words
are shown to be the inverses of the published preferred-longitude words,
not equal to them. This fixes the orientation discrepancy without claiming
that the computational cusp is already marked as a particular component.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE322 = ROOT / "certificados/borromean_stage322_longitude_commutator_audit.json"
OUTPUT = ROOT / "certificados/borromean_stage323_preferred_longitude_orientation.json"


def reduce_word(word):
    out = []
    for name, sign in word:
        if out and out[-1][0] == name and out[-1][1] == -sign:
            out.pop()
        else:
            out.append((name, sign))
    return out


def inverse(word):
    return [(name, -sign) for name, sign in reversed(word)]


def exponent_sum(word):
    result = {}
    for name, sign in word:
        result[name] = result.get(name, 0) + sign
    return {k: v for k, v in sorted(result.items()) if v}


def main():
    stage322 = json.loads(STAGE322.read_text(encoding="utf-8"))
    assert stage322["status"] == "LONGITUDE_CANDIDATES_REWRITTEN_AS_MERIDIAN_COMMUTATORS"

    # Meilhan, Example 3.6, as transcribed and audited in diary Stage 185.
    preferred = {
        1: [("m3", -1), ("m2", 1), ("m3", 1), ("m2", -1)],
        2: [("m1", -1), ("m3", 1), ("m1", 1), ("m3", -1)],
        3: [("m2", -1), ("m1", 1), ("m2", 1), ("m1", -1)],
    }

    rows = {}
    for i in (1, 2, 3):
        candidate = [tuple(x) for x in stage322["candidate_longitudes"][str(i)]["longitude_candidate_word"]]
        published = preferred[i]
        assert reduce_word(candidate) == reduce_word(inverse(published)), (
            i, candidate, inverse(published)
        )
        assert reduce_word(candidate) != reduce_word(published)
        assert exponent_sum(candidate) == {}
        assert exponent_sum(published) == {}
        rows[str(i)] = {
            "meilhan_preferred_longitude_word": published,
            "stage322_candidate_word": candidate,
            "stage322_candidate_equals_inverse_of_preferred": True,
            "candidate_equals_preferred": False,
            "candidate_and_preferred_have_zero_exponent_sum": True,
            "orientation_relation": "candidate = preferred_longitude^{-1}"
        }

    payload = {
        "stage": 323,
        "status": "PREFERRED_LONGITUDE_ORIENTATION_REVERSED_RELATION_CERTIFIED",
        "source": {
            "author": "Jean-Baptiste Meilhan",
            "work": "Linking number and Milnor invariants",
            "location": "Example 3.6, p. 4; explicit longitudes and cyclic permutation",
            "url": "https://arxiv.org/abs/1812.03319"
        },
        "free_group_basis": ["m1", "m2", "m3"],
        "component_comparisons": rows,
        "checks": {
            "all_three_exact_inverse_equalities": True,
            "all_three_words_differ_from_preferred_orientation": True,
            "all_six_words_have_zero_exponent_sum": True,
            "stage322_certificate_input": True
        },
        "interpretation": "The Stage 322 peripheral cycles are oriented oppositely to the preferred-longitude words in Meilhan's diagrammatic convention, for each of the three cyclic component labels. Since inversion preserves zero exponent sum, the algebraic zero-framing condition is compatible, but this comparison does not identify the cusp component or construct a marked peripheral map.",
        "limitations": [
            "The correspondence of the computational cusp to component 1, 2, or 3 is unresolved.",
            "The direction of the semisimplicial peripheral cycle relative to the source's oriented component has not been transported by a certified ambient map.",
            "Zero exponent sum in the meridian generators is not by itself a geometric proof of preferred framing; the identification relies on comparison with the source's preferred-longitude words.",
            "No full marked isomorphism of fundamental-group presentations is constructed."
        ],
        "verifier": "scripts/borromean_stage323_preferred_longitude_orientation.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    for i in (1, 2, 3):
        print(f"Component {i}: Stage322 candidate = inverse(Meilhan longitude): PASS")
        print(f"Component {i}: candidate != preferred orientation: PASS")
    print("All candidate and preferred words have zero exponent sum: PASS")
    print("Stage 323: OPPOSITE PERIPHERAL ORIENTATION CERTIFIED; CUSP MARKING OPEN")


if __name__ == "__main__":
    main()
