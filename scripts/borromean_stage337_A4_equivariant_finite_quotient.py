#!/usr/bin/env python3
"""Stage 337: construct an A4 quotient compatible with the C3 symmetry.

The three Borromean meridians map to the three nonidentity elements of V4,
and the order-three symmetry maps to a 3-cycle normalizing V4. This gives
an equivariant finite quotient G semidirect C3 -> V4 semidirect C3 ~= A4.
We also classify the order-three subgroups in A4 to assess the resolving
power of this quotient for the singular-axis conjugacy problem.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIETZE = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
STAGE332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
STAGE336 = ROOT / "certificados/borromean_stage336_orbifold_homology_and_singular_meridians.json"
OUTPUT = ROOT / "certificados/borromean_stage337_A4_equivariant_finite_quotient.json"

ID = (0, 1, 2, 3)
M1 = (1, 0, 3, 2)  # (01)(23)
M2 = (2, 3, 0, 1)  # (02)(13)
M3 = (3, 2, 1, 0)  # (03)(12)
Q = (2, 0, 1, 3)   # conjugates M1 -> M2 -> M3 -> M1


def mul(a, b):
    """Permutation composition a o b."""
    return tuple(a[b[i]] for i in range(4))


def inv(a):
    out = [0] * 4
    for i, value in enumerate(a):
        out[value] = i
    return tuple(out)


def power(a, n):
    out = ID
    for _ in range(n):
        out = mul(out, a)
    return out


def conjugate(a, b):
    return mul(mul(a, b), inv(a))


def eval_word(word, assignment):
    out = ID
    for name, sign in word:
        letter = assignment[name]
        out = mul(out, letter if sign == 1 else inv(letter))
    return out


def closure(generators):
    group = {ID}
    frontier = [ID]
    while frontier:
        x = frontier.pop()
        for g in generators:
            y = mul(x, g)
            if y not in group:
                group.add(y)
                frontier.append(y)
    return group


def main():
    tietze = json.loads(TIETZE.read_text(encoding="utf-8"))
    stage332 = json.loads(STAGE332.read_text(encoding="utf-8"))
    stage336 = json.loads(STAGE336.read_text(encoding="utf-8"))

    assert stage332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert stage332["checks"]["sigma_cycles_the_three_peripheral_meridians"]
    assert stage336["status"] == "orbifold_group_abelianization_Z_plus_Z3"

    # Invert the Stage 329 marking:
    # g665=m1, g68=m1*m2^-1=m3, g668=m3^-1=m3.
    assignment = {
        "g68": mul(M1, inv(M2)),
        "g665": M1,
        "g668": inv(M3)
    }
    assert assignment == {"g68": M3, "g665": M1, "g668": M3}

    distinct = []
    for row in tietze["remaining_relators"]:
        word = [(name, int(sign)) for name, sign in row]
        if word not in distinct:
            distinct.append(word)
    assert len(distinct) == 2
    relator_images = [eval_word(word, assignment) for word in distinct]
    assert relator_images == [ID, ID]

    sigma = {
        name: [(letter, int(sign)) for letter, sign in word]
        for name, word in stage332["sigma_on_tietze_generators"].items()
    }
    sigma_images = {
        name: eval_word(word, assignment)
        for name, word in sigma.items()
    }
    expected_sigma_images = {
        name: conjugate(Q, image)
        for name, image in assignment.items()
    }
    assert sigma_images == expected_sigma_images
    assert power(Q, 3) == ID
    assert conjugate(Q, M1) == M2
    assert conjugate(Q, M2) == M3
    assert conjugate(Q, M3) == M1

    image_group = closure([assignment["g68"], assignment["g665"], assignment["g668"], Q])
    assert len(image_group) == 12
    assert all(
        sum(1 for i in range(4) if p[i] != i) % 2 == 0
        for p in image_group
    )

    # Enumerate the four cyclic subgroups of order 3 in A4.
    order_three = {p for p in image_group if p != ID and power(p, 3) == ID}
    assert len(order_three) == 8
    subgroups = set()
    for p in order_three:
        subgroup = frozenset((ID, p, power(p, 2)))
        subgroups.add(subgroup)
    assert len(subgroups) == 4

    # A4 conjugation acts transitively on its four C3 subgroups.
    subgroup_list = list(subgroups)
    orbit = set()
    for h in image_group:
        orbit.add(frozenset(conjugate(h, p) for p in next(iter(subgroups))))
    # Verify transitivity directly for every subgroup.
    for subgroup in subgroups:
        conjugates = {
            frozenset(conjugate(h, p) for p in subgroup)
            for h in image_group
        }
        assert conjugates == subgroups

    centralizer_Q = {h for h in image_group if mul(h, Q) == mul(Q, h)}
    assert len(centralizer_Q) == 3

    payload = {
        "stage": 337,
        "status": "equivariant_A4_finite_quotient_certified",
        "target_group": "A4 = V4 semidirect C3",
        "permutation_convention": "tuples encode permutations; multiplication is a o b",
        "meridian_images": {
            "m1": list(M1),
            "m2": list(M2),
            "m3": list(M3),
            "cycle": "m1 -> m2 -> m3 -> m1"
        },
        "tietze_generator_images": {
            name: list(image) for name, image in assignment.items()
        },
        "symmetry_image": list(Q),
        "checks": {
            "both_tietze_relators_map_to_identity": True,
            "sigma_action_is_conjugation_by_Q": True,
            "Q_has_exact_order_three": True,
            "sigma_cycles_the_three_V4_meridians": True,
            "generated_image_group_has_order_12": True,
            "generated_image_group_is_A4": True,
            "A4_has_eight_elements_of_order_three": True,
            "A4_has_four_cyclic_order_three_subgroups": True,
            "A4_conjugates_the_four_C3_subgroups_transitively": True,
            "centralizer_of_Q_in_A4_has_order_three": True
        },
        "singular_axis_conjugacy_information": {
            "image_of_local_isotropy": "a cyclic subgroup of order 3 in A4",
            "all_order_three_subgroups_in_A4_are_conjugate": True,
            "this_quotient_distinguishes_singular_axis_classes": False,
            "interpretation": "The A4 quotient is compatible with the geometric C3 action, but all C3 subgroups of A4 are conjugate. It therefore cannot distinguish different singular geodesic components or count them."
        },
        "interpretation": "There is a nonabelian finite quotient of the orbifold group onto A4 that respects the order-three symmetry and cyclically permutes the three meridian images in V4. The quotient is a consistency check for the semidirect product, but is too coarse to resolve the singular-axis conjugacy classes.",
        "limitations": [
            "The finite quotient does not identify the primitive fixed-subgroup generator h.",
            "It does not determine the number of singular geodesic components.",
            "It does not distinguish conjugacy classes of singular axes because all C3 subgroups of A4 are conjugate.",
            "No explicit word-level solution of the nonabelian 1-cocycle equation is obtained."
        ],
        "verifier": "scripts/borromean_stage337_A4_equivariant_finite_quotient.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Two Tietze relators vanish in A4: PASS")
    print("Sigma action equals conjugation by Q: PASS")
    print("Generated image is A4 of order 12: PASS")
    print("Four C3 subgroups are conjugate in A4: PASS")
    print("Finite quotient does not distinguish singular axes: PASS")
    print("Stage 337: EQUIVARIANT A4 QUOTIENT CERTIFIED")


if __name__ == "__main__":
    main()
