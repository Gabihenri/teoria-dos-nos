#!/usr/bin/env python3
"""Stage 321: finite-group compatibility of Meilhan Wirtinger data with Stage 320.

Enumerate all assignments m1,m2,m3 in S3, derive n1,n2,n3 from the first
three Wirtinger relations, and test the remaining three. For each component,
test the diagrammatic peripheral candidate longitude against the exact
meridian/longitude images computed on the semisimplicial strand cusp.

This is a compatibility test of finite quotients, NOT a marked isomorphism
between the semisimplicial and Wirtinger fundamental groups.
"""
import itertools
import json
from pathlib import Path

from borromean_meilhan_crossing_incidence import CROSSINGS

ROOT = Path(__file__).resolve().parents[1]
PERIPHERAL = ROOT / "certificados/borromean_stage320_peripheral_S3_images.json"
OUTPUT = ROOT / "certificados/borromean_stage321_wirtinger_S3_compatibility.json"

IDENTITY = (0, 1, 2)
S3 = tuple(itertools.permutations(range(3)))


def multiply(p, q):
    """Permutation product p*q: apply q first, then p."""
    return tuple(p[q[i]] for i in range(3))


def inverse(p):
    out = [0, 0, 0]
    for i, image in enumerate(p):
        out[image] = i
    return tuple(out)


def evaluate(word, assignment):
    value = IDENTITY
    for name, exponent in word:
        x = assignment[name]
        value = multiply(value, x if exponent == 1 else inverse(x))
    return value


def generated_subgroup_size(generators):
    subgroup = {IDENTITY}
    changed = True
    while changed:
        changed = False
        for a in tuple(subgroup):
            for b in generators:
                for x in (multiply(a, b), multiply(a, inverse(b))):
                    if x not in subgroup:
                        subgroup.add(x)
                        changed = True
    return len(subgroup)


def derive_n(m1, m2, m3):
    n1 = multiply(multiply(m3, m1), inverse(m3))
    n2 = multiply(multiply(m1, m2), inverse(m1))
    n3 = multiply(multiply(m2, m3), inverse(m2))
    return n1, n2, n3


def main():
    peripheral = json.loads(PERIPHERAL.read_text(encoding="utf-8"))
    mu_target = tuple(peripheral["peripheral_images"]["mu_strand"]["S3_image"])
    lambda_target = tuple(peripheral["peripheral_images"]["lambda_strand"]["S3_image"])
    assert mu_target != IDENTITY and lambda_target != IDENTITY

    expected = {
        "C1": ("n1", "m1", "m3", +1),
        "C2": ("n2", "m2", "m1", +1),
        "C3": ("n3", "m3", "m2", +1),
        "C4": ("m2", "n2", "n1", -1),
        "C5": ("m3", "n3", "n2", -1),
        "C6": ("m1", "n1", "n3", -1),
    }
    actual = {
        row["id"]: (
            row["under_out"], row["under_in"], row["over"],
            int(row["conjugation_epsilon"])
        )
        for row in CROSSINGS
    }
    assert actual == expected, (actual, expected)

    # The peripheral candidate for each component is the product of its
    # two over-arcs in the order forced by the two under-crossing equations.
    # For component 1: m1 = (n3^-1*m3) m1 (n3^-1*m3)^-1.
    # Cyclically: lambda_2=n1^-1*m1; lambda_3=n2^-1*m2.
    solutions = []
    matching_by_component = {1: [], 2: [], 3: []}
    valid_count = 0

    for m1, m2, m3 in itertools.product(S3, repeat=3):
        n1, n2, n3 = derive_n(m1, m2, m3)
        # Check the three return-under-crossing relations exactly.
        if multiply(multiply(inverse(n1), n2), n1) != m2:
            continue
        if multiply(multiply(inverse(n2), n3), n2) != m3:
            continue
        if multiply(multiply(inverse(n3), n1), n3) != m1:
            continue
        valid_count += 1

        meridians = {1: m1, 2: m2, 3: m3}
        longitudes = {
            1: multiply(inverse(n3), m3),
            2: multiply(inverse(n1), m1),
            3: multiply(inverse(n2), m2),
        }
        # Each candidate longitude must centralize its own meridian.
        for component in (1, 2, 3):
            assert multiply(meridians[component], longitudes[component]) == multiply(
                longitudes[component], meridians[component]
            )

            if (meridians[component] == mu_target
                    and longitudes[component] == lambda_target):
                row = {
                    "component": component,
                    "m1": list(m1), "m2": list(m2), "m3": list(m3),
                    "n1": list(n1), "n2": list(n2), "n3": list(n3),
                    "candidate_longitude": list(longitudes[component]),
                    "generated_subgroup_order": generated_subgroup_size((m1, m2, m3))
                }
                matching_by_component[component].append(row)

    for component in (1, 2, 3):
        assert len(matching_by_component[component]) == 6, (
            component, len(matching_by_component[component])
        )
        assert all(
            row["generated_subgroup_order"] == 6
            for row in matching_by_component[component]
        )

    payload = {
        "stage": 321,
        "status": "S3_PERIPHERAL_COMPATIBILITY_CONFIRMED_NOT_MARKED_IDENTIFICATION",
        "group": "S3",
        "permutation_convention": "A permutation is stored as (image(0),image(1),image(2)); p*q applies q first, then p.",
        "input_peripheral_images": {
            "mu_strand": list(mu_target),
            "lambda_strand": list(lambda_target)
        },
        "wirtinger_equations_source": "scripts/borromean_meilhan_crossing_incidence.py",
        "candidate_longitude_words": {
            "component_1": "n3^-1*m3",
            "component_2": "n1^-1*m1",
            "component_3": "n2^-1*m2"
        },
        "checks": {
            "crossing_equations_match_incidence_source": True,
            "S3_assignments_examined": 216,
            "valid_wirtinger_representations": valid_count,
            "matching_assignments_per_component": {
                str(i): len(matching_by_component[i]) for i in (1, 2, 3)
            },
            "all_matching_representations_are_surjective": True,
            "candidate_longitudes_centralize_own_meridians": True,
            "all_three_component_labels_are_compatible": True
        },
        "matching_assignments": {
            str(i): matching_by_component[i] for i in (1, 2, 3)
        },
        "interpretation": "For each of the three possible Wirtinger component labels, there are six surjective S3 representations whose meridian and candidate longitude images agree exactly with the selected semisimplicial cusp images. This establishes finite-quotient compatibility, not a marked isomorphism or a cusp-to-component identification.",
        "limitations": [
            "The candidate longitude words are extracted from the two crossing conjugations and require a separate framing/preferred-longitude audit.",
            "The C3 symmetry of the encoded diagram leaves the component index unresolved.",
            "Agreement of one finite quotient on a peripheral subgroup does not construct a homomorphism between the full fundamental groups.",
            "No ambient whisker from the semisimplicial basepoint to a named Wirtinger basepoint is supplied."
        ],
        "verifier": "scripts/borromean_stage321_wirtinger_S3_peripheral_compatibility.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Wirtinger crossing equations match source: PASS")
    print("S3 assignments examined:", 216)
    print("Valid Wirtinger representations:", valid_count)
    for component in (1, 2, 3):
        print(
            f"Component {component}: {len(matching_by_component[component])} "
            "exact peripheral matches; all surjective: PASS"
        )
    print("Candidate longitudes centralize own meridians: PASS")
    print("Stage 321: FINITE-QUOTIENT COMPATIBILITY CONFIRMED; MARKING OPEN")


if __name__ == "__main__":
    main()
