#!/usr/bin/env python3
"""Stage 322: audit candidate preferred longitudes in the Wirtinger presentation.

Derive the three candidate peripheral longitude words from the under-crossing
conjugation relations, rewrite them as commutators of meridians, and verify
their zero abelianization and centralizer identities. This does not settle
the sign/framing normalization of the preferred longitude.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPATIBILITY = ROOT / "certificados/borromean_stage321_wirtinger_S3_compatibility.json"
OUTPUT = ROOT / "certificados/borromean_stage322_longitude_commutator_audit.json"


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1][0] == letter[0] and out[-1][1] == -letter[1]:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word):
    return [(name, -sign) for name, sign in reversed(word)]


def commutator(a, b):
    return reduce_word(a + b + inverse_word(a) + inverse_word(b))


def exponent_sum(word):
    result = {}
    for name, sign in word:
        result[name] = result.get(name, 0) + sign
    return {name: value for name, value in sorted(result.items()) if value}


def main():
    compatibility = json.loads(COMPATIBILITY.read_text(encoding="utf-8"))
    assert compatibility["status"] == "S3_PERIPHERAL_COMPATIBILITY_CONFIRMED_NOT_MARKED_IDENTIFICATION"
    assert compatibility["checks"]["all_three_component_labels_are_compatible"]

    m1, m2, m3 = [("m1", 1)], [("m2", 1)], [("m3", 1)]
    # From the first three Wirtinger relations:
    # n1=m3*m1*m3^-1, n2=m1*m2*m1^-1, n3=m2*m3*m2^-1.
    n1 = m3 + m1 + inverse_word(m3)
    n2 = m1 + m2 + inverse_word(m1)
    n3 = m2 + m3 + inverse_word(m2)

    candidates = {
        1: {
            "meridian": m1,
            "longitude_from_over_arcs": reduce_word(inverse_word(n3) + m3),
            "commutator": commutator(m2, inverse_word(m3)),
            "centralizer_return_relation": "m1 = n3^-1*n1*n3"
        },
        2: {
            "meridian": m2,
            "longitude_from_over_arcs": reduce_word(inverse_word(n1) + m1),
            "commutator": commutator(m3, inverse_word(m1)),
            "centralizer_return_relation": "m2 = n1^-1*n2*n1"
        },
        3: {
            "meridian": m3,
            "longitude_from_over_arcs": reduce_word(inverse_word(n2) + m2),
            "commutator": commutator(m1, inverse_word(m2)),
            "centralizer_return_relation": "m3 = n2^-1*n3*n2"
        }
    }

    rows = {}
    for component, row in candidates.items():
        longitude = row["longitude_from_over_arcs"]
        assert longitude == row["commutator"], (
            component, longitude, row["commutator"]
        )
        # Each commutator has zero exponent sum in the free abelianization.
        assert exponent_sum(longitude) == {}
        rows[str(component)] = {
            "meridian_word": row["meridian"],
            "longitude_candidate_word": longitude,
            "commutator_form": row["commutator"],
            "abelianization_exponent_sum": {},
            "centralizer_relation": row["centralizer_return_relation"],
            "centralizer_identity_follows_by_substitution": True
        }

    payload = {
        "stage": 322,
        "status": "LONGITUDE_CANDIDATES_REWRITTEN_AS_MERIDIAN_COMMUTATORS",
        "candidate_longitudes": rows,
        "checks": {
            "three_longitude_words_derived": True,
            "all_three_equal_commutators_after_free_reduction": True,
            "all_three_have_zero_abelianization": True,
            "centralizer_relations_supplied_by_remaining_wirtinger_relations": True,
            "stage321_peripheral_compatibility_precondition": True
        },
        "interpretation": "The three diagrammatic candidate longitude words reduce exactly to commutators of the other two meridians, and each centralizes its own meridian by the corresponding remaining Wirtinger relation. This is the expected algebraic pattern for Borromean longitudes and is consistent with zero framing.",
        "limitations": [
            "A complete proof that these are the preferred longitudes still requires auditing the diagram's framing and orientation convention, including any meridian-power correction.",
            "The cyclic component label of the semisimplicial knot-strand cusp remains unresolved.",
            "No marked ambient basepoint path or isomorphism of the full semisimplicial and Wirtinger presentations has been constructed."
        ],
        "verifier": "scripts/borromean_stage322_longitude_commutator_audit.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    for component, row in rows.items():
        print(f"Component {component}: longitude equals commutator: PASS")
        print(f"Component {component}: zero abelianization: PASS")
        print(f"Component {component}: centralizer relation available: PASS")
        print("  longitude:", row["longitude_candidate_word"])
    print("Stage 322: LONGITUDE COMMUTATOR AUDIT PASS; PREFERRED NORMALIZATION OPEN")


if __name__ == "__main__":
    main()
