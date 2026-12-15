#!/usr/bin/env python3
"""Stage 342: Reidemeister-Schreier presentation of K=ker(G -> V4).

Use the transversal {1,m1,m2,m3}. Compute the nine Schreier generators,
rewrite R2,R3 from each of the four cosets, and verify every rewrite by
expanding it back to the original free group. The C3 action permutes the
Schreier generators by simultaneous cyclic shift of their indices.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE329 = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
STAGE337 = ROOT / "certificados/borromean_stage337_A4_equivariant_finite_quotient.json"
STAGE340 = ROOT / "certificados/borromean_stage340_explicit_normal_closure_sigma.json"
OUTPUT = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel_presentation.json"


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


def multiply_words(*words):
    return reduce_word([letter for word in words for letter in word])


def cycle_component(i):
    return i % 3 + 1


def rep_word(coset):
    if coset == 0:
        return []
    return [(f"m{coset}", 1)]


def schreier_name(i, j):
    return f"s{i}{j}"


def schreier_generator_word(i, j):
    # s(t_i,m_j) = t_i*m_j*t_(i xor j)^-1 in the V4 quotient.
    target = i ^ j
    return multiply_words(rep_word(i), [(f"m{j}", 1)], inverse_word(rep_word(target)))


def rewrite_word(start_coset, word):
    current = start_coset
    out = []
    for name, sign in word:
        j = int(name[1:])
        if sign == 1:
            if current != 0:
                out.append((schreier_name(current, j), 1))
            current ^= j
        else:
            previous = current ^ j
            if previous != 0:
                out.append((schreier_name(previous, j), -1))
            current = previous
    return reduce_word(out), current


def expand_schreier_word(word, generators):
    out = []
    for name, sign in word:
        image = generators[name]
        out.extend(image if sign == 1 else inverse_word(image))
    return reduce_word(out)


def apply_sigma_to_schreier_word(word):
    out = []
    for name, sign in word:
        i, j = int(name[1]), int(name[2])
        out.append((schreier_name(cycle_component(i), cycle_component(j)), sign))
    return reduce_word(out)


def main():
    s329 = json.loads(STAGE329.read_text(encoding="utf-8"))
    s337 = json.loads(STAGE337.read_text(encoding="utf-8"))
    s340 = json.loads(STAGE340.read_text(encoding="utf-8"))

    assert s329["status"] == "explicit_nielsen_isomorphism_to_wirtinger_presentation_certified"
    assert s337["status"] == "equivariant_A4_finite_quotient_certified"
    assert s337["checks"]["generated_image_group_is_A4"]
    assert s337["checks"]["sigma_cycles_the_three_V4_meridians"]
    assert s340["status"] == "explicit_normal_closure_certificates_for_sigma_relators_verified"
    assert s329["checks"]["R1_is_in_normal_closure_of_R2_R3"]

    R = {
        name: [(g, int(e)) for g, e in word]
        for name, word in s329["target_presentation"]["relators"].items()
    }
    assert set(R) == {"R1", "R2", "R3"}

    # The quotient V4 is represented by bit labels 0,1,2,3; multiplication is XOR.
    # Its three nonidentity elements are the meridian images m1,m2,m3.
    schreier_generators = {
        schreier_name(i, j): schreier_generator_word(i, j)
        for i in (1, 2, 3) for j in (1, 2, 3)
    }
    assert len(schreier_generators) == 9

    relators = {}
    expansions = {}
    for coset in (0, 1, 2, 3):
        for relator_name in ("R2", "R3"):
            rewritten, final_coset = rewrite_word(coset, R[relator_name])
            assert final_coset == coset
            expanded = expand_schreier_word(rewritten, schreier_generators)
            expected = multiply_words(
                rep_word(coset), R[relator_name], inverse_word(rep_word(coset))
            )
            assert expanded == expected
            key = f"t{coset}_{relator_name}"
            relators[key] = rewritten
            expansions[key] = {
                "expanded_word": expanded,
                "expected_conjugate": expected,
                "exact_match": True
            }

    # sigma(s_ij)=s_(i+1,j+1), with indices cycled 1->2->3->1.
    sigma_generators = {
        name: schreier_name(cycle_component(int(name[1])), cycle_component(int(name[2])))
        for name in schreier_generators
    }
    for name, image_name in sigma_generators.items():
        lhs = [
            (letter, sign)
            for letter, sign in schreier_generators[name]
        ]
        rhs = [
            (letter, sign)
            for letter, sign in schreier_generators[image_name]
        ]
        tau_lhs = []
        for letter, sign in lhs:
            idx = int(letter[1:])
            tau_lhs.append((f"m{cycle_component(idx)}", sign))
        assert reduce_word(tau_lhs) == rhs

    # Exact C3 orbits of the nine Schreier generators.
    orbits = [
        ["s11", "s22", "s33"],
        ["s12", "s23", "s31"],
        ["s13", "s21", "s32"]
    ]
    for orbit in orbits:
        for k in range(3):
            assert sigma_generators[orbit[k]] == orbit[(k + 1) % 3]

    payload = {
        "stage": 342,
        "status": "index_four_kernel_reidemeister_schreier_presentation_certified",
        "subgroup": {
            "definition": "K = ker(G -> V4)",
            "index": 4,
            "quotient": "V4 = {1,m1,m2,m3}",
            "sigma_invariant": True,
            "transversal": {
                "1": [],
                "m1": [["m1", 1]],
                "m2": [["m2", 1]],
                "m3": [["m3", 1]]
            }
        },
        "schreier_generators": schreier_generators,
        "presentation": {
            "generators": list(schreier_generators),
            "relators": relators,
            "relator_count": len(relators),
            "rank_check": "index-four subgroup of F3 has Schreier rank 4*(3-1)+1=9"
        },
        "relator_expansion_certificates": expansions,
        "induced_sigma": {
            "generator_permutation": sigma_generators,
            "orbits": orbits,
            "order": 3,
            "verified": True
        },
        "checks": {
            "nine_schreier_generators": True,
            "eight_reidemeister_schreier_relators": True,
            "all_rewrites_expand_to_exact_conjugates_of_R2_R3": True,
            "K_is_sigma_invariant": True,
            "sigma_action_is_simultaneous_cyclic_shift": True,
            "three_generator_orbits_of_length_three": True
        },
        "interpretation": "The index-four kernel K has an explicit nine-generator, eight-relator Reidemeister-Schreier presentation. The C3 action is especially simple on this basis: it cyclically shifts both indices of s_ij, giving three orbits of length three.",
        "limitations": [
            "The presentation has not yet been Tietze-simplified.",
            "The abelianization H1(K) and the induced C3-module structure are not computed here.",
            "No classification of H1(C3,K) or H1(C3,G) is claimed."
        ],
        "verifier": "scripts/borromean_stage342_reidemeister_schreier_kernel_presentation.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Index-four subgroup K=ker(G -> V4): PASS")
    print("Nine Schreier generators: PASS")
    print("Eight relators rewritten and expanded exactly: PASS")
    print("sigma acts by simultaneous cyclic shift: PASS")
    print("Stage 342: REIDEMEISTER-SCHREIER PRESENTATION CERTIFIED")


if __name__ == "__main__":
    main()
