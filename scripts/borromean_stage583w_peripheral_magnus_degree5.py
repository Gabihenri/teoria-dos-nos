#!/usr/bin/env python3
"""Stage 583-W: degree-five peripheral longitude obstruction.

Uses the globally marked based peripheral pairs from Stages 448-451 and the
612 S5 survivors. The meridian conjugator is forced by the based meridian
words and each candidate map; no independent conjugator search is performed.
The preferred longitude is tested modulo the complete truncated Magnus
normal-closure module through degree five.

A failure is a rigorous obstruction in the tested finite nilpotent quotient.
A pass is only a necessary condition, not a proof in the full group.
"""
import itertools
import json
import zipfile
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "certificados"
OUT = CERT / "borromean_stage583w_peripheral_magnus_degree5.json"
STAGE329 = CERT / "borromean_stage329_explicit_wirtinger_isomorphism.json"
STAGE448 = CERT / "borromean_stage448_simultaneous_peripheral_normalization.json"
STAGE449 = CERT / "borromean_stage449_simultaneous_peripheral_normalization_boundary3.json"
STAGE450 = CERT / "borromean_stage450_simultaneous_peripheral_normalization_boundary2.json"
STAGE451 = CERT / "borromean_stage451_peripheral_synthesis_audit.json"
STAGE582_JSON = Path("stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json")
STAGE583F_JSON = Path("stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json")

MAX_DEGREE = 5
PRIMES = (5, 7, 11, 101)
MONOMIALS = {
    degree: tuple(itertools.product((1, 2, 3), repeat=degree))
    for degree in range(3, MAX_DEGREE + 1)
}
OFFSETS = {}
offset = 0
for degree in range(3, MAX_DEGREE + 1):
    OFFSETS[degree] = offset
    offset += 3 ** degree
VECTOR_DIMENSION = offset
DIM34 = 3**3 + 3**4


def red(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inv(word):
    return tuple(-x for x in reversed(word))


def mul(*words):
    return red(tuple(x for word in words for x in word))


def parse_word(items):
    names = {"m1": 1, "m2": 2, "m3": 3}
    return red(tuple(names[name] * sign for name, sign in items))


def substitute(word, images):
    result = []
    for letter in word:
        image = images[abs(letter)]
        result.extend(image if letter > 0 else inv(image))
    return red(result)


def multiply(left, right, prime):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if len(a) + len(b) <= MAX_DEGREE:
                key = a + b
                result[key] = (result.get(key, 0) + ca * cb) % prime
    return {key: value for key, value in result.items() if value % prime}


def magnus(word, prime):
    result = {(): 1}
    for letter in word:
        generator = abs(letter)
        if letter > 0:
            factor = {(): 1, (generator,): 1}
        else:
            factor = {
                (): 1,
                **{(generator,) * degree: (-1) ** degree
                   for degree in range(1, MAX_DEGREE + 1)}
            }
        result = multiply(result, factor, prime)
    return {key: value % prime for key, value in result.items() if value % prime}


def vectorize(polynomial, prime):
    return [
        polynomial.get(monomial, 0) % prime
        for degree in range(3, MAX_DEGREE + 1)
        for monomial in MONOMIALS[degree]
    ]


def devectorize(vector):
    polynomial = {}
    for degree in range(3, MAX_DEGREE + 1):
        start = OFFSETS[degree]
        for index, monomial in enumerate(MONOMIALS[degree]):
            coefficient = vector[start + index]
            if coefficient:
                polynomial[monomial] = coefficient
    return polynomial


def reduce_vector(vector, basis, prime):
    result = [value % prime for value in vector]
    for column in range(len(result)):
        coefficient = result[column]
        if not coefficient:
            continue
        if column not in basis:
            return result, column
        pivot = basis[column]
        result = [(x - coefficient * y) % prime
                  for x, y in zip(result, pivot)]
    return result, None


def insert_vector(vector, basis, prime):
    reduced, pivot = reduce_vector(vector, basis, prime)
    if pivot is None:
        return False
    inverse = pow(reduced[pivot], -1, prime)
    basis[pivot] = [(value * inverse) % prime for value in reduced]
    return True


def conjugate_vector(vector, generator, sign, prime):
    if sign == 1:
        left = {(): 1, (generator,): 1}
        right = {
            (): 1,
            **{(generator,) * degree: (-1) ** degree
               for degree in range(1, MAX_DEGREE + 1)}
        }
    else:
        left = {
            (): 1,
            **{(generator,) * degree: (-1) ** degree
               for degree in range(1, MAX_DEGREE + 1)}
        }
        right = {(): 1, (generator,): 1}
    return vectorize(
        multiply(multiply(left, devectorize(vector), prime), right, prime),
        prime
    )


def normal_module(relators, prime):
    basis = {}
    queue = deque()
    for relator in relators:
        expansion = magnus(relator, prime)
        assert expansion.get((), 0) == 1
        assert not any(len(word) in (1, 2) for word in expansion)
        vector = vectorize(expansion, prime)
        assert insert_vector(vector, basis, prime)
        queue.append(vector)
    while queue:
        vector = queue.popleft()
        for generator in (1, 2, 3):
            for sign in (1, -1):
                conjugated = conjugate_vector(vector, generator, sign, prime)
                if insert_vector(conjugated, basis, prime):
                    queue.append(conjugated)
    for vector in basis.values():
        for generator in (1, 2, 3):
            for sign in (1, -1):
                _, pivot = reduce_vector(
                    conjugate_vector(vector, generator, sign, prime),
                    basis, prime
                )
                assert pivot is None
    return basis


def in_module(word, basis, prime):
    expansion = magnus(word, prime)
    assert expansion.get((), 0) == 1
    if any(len(item) in (1, 2) for item in expansion):
        return False
    _, pivot = reduce_vector(vectorize(expansion, prime), basis, prime)
    return pivot is None


def candidate_images(signs, conjugators):
    return {
        i: mul(tuple(conjugators[i - 1]),
               ((i % 3 + 1) * signs[i - 1],),
               inv(tuple(conjugators[i - 1])))
        for i in (1, 2, 3)
    }


def load_json(path):
    return json.loads(path.read_text())


def main():
    stage329 = json.loads(STAGE329.read_text())
    stage448 = json.loads(STAGE448.read_text())
    stage449 = json.loads(STAGE449.read_text())
    stage450 = json.loads(STAGE450.read_text())
    stage451 = json.loads(STAGE451.read_text())
    stage582 = load_json(STAGE582_JSON)
    stage583f = load_json(STAGE583F_JSON)

    assert stage329["stage"] == 329
    assert stage448["stage"] == 448
    assert stage449["stage"] == 449
    assert stage450["stage"] == 450
    assert stage451["stage"] == 451
    assert stage451["status"] == "verified_cross_certificate_synthesis_all_three_peripheral_tori"
    assert stage451["matching"]["bijection"] is True
    assert stage582["stage"] == 582
    assert stage583f["stage"] == "583-F"

    relators = [
        parse_word(stage329["target_presentation"]["relators"][f"R{i}"])
        for i in (1, 2, 3)
    ]

    # One common global marking, indexed by the Wirtinger component.
    # Each q satisfies mu_normalized = q*m_i*q^-1; each longitude word is
    # the based lift of the inverse preferred longitude in this marking.
    pairs = {
        1: {
            "boundary": 2,
            "q": (),
            "meridian": (1,),
            "longitude": parse_word(stage450["based_longitude"]),
            "target_longitude": parse_word(stage450["preferred_longitude_target"]),
        },
        2: {
            "boundary": 1,
            "q": tuple(parse_word(stage448["simultaneous_conjugator_q"])),
            "meridian": parse_word(stage448["normalization"]["normalized_meridian_word"]),
            "longitude": parse_word(stage448["based_longitude"]),
            "target_longitude": parse_word(stage448["preferred_longitude_target"]),
        },
        3: {
            "boundary": 3,
            "q": tuple(parse_word(stage449["simultaneous_conjugator_q"])),
            "meridian": parse_word(stage449["normalization"]["normalized_meridian_word"]),
            "longitude": parse_word(stage449["based_longitude"]),
            "target_longitude": parse_word(stage449["preferred_longitude_target"]),
        },
    }
    # Verify the source meridians are exactly q*m_i*q^-1.
    for component, pair in pairs.items():
        assert pair["meridian"] == mul(pair["q"], (component,), inv(pair["q"])), component
    assert stage451["matching"]["boundary_1"] == "Wirtinger m2"
    assert stage451["matching"]["boundary_2"] == "Wirtinger m1"
    assert stage451["matching"]["boundary_3"] == "Wirtinger m3"

    survivors = {
        tuple(item["signs"]): set(item["survivor_candidate_indices_in_stage582"])
        for item in stage583f["per_sign_pattern"]
    }
    assert sum(len(indices) for indices in survivors.values()) == 612
    expected_signs = [tuple(item["signs"]) for item in stage582["per_sign_pattern"]]
    assert expected_signs == list(survivors)

    prime_results = {}
    per_candidate_results = {}
    for prime in PRIMES:
        module = normal_module(relators, prime)
        assert len(module) == 26, (prime, len(module))
        projected = {}
        for vector in module.values():
            insert_vector(vector[:DIM34], projected, prime)
        assert len(projected) == 8, (prime, len(projected))

        tested = 0
        pair_passes = {component: 0 for component in (1, 2, 3)}
        all_three_pass = 0
        orientation_patterns = {}
        orientation_option_counts = {
            component: {"+1_only": 0, "-1_only": 0, "both": 0}
            for component in (1, 2, 3)
        }
        failures = []
        prime_candidate_pass = set()

        for signs in expected_signs:
            conjugator_rows = stage582["per_sign_pattern"][
                expected_signs.index(signs)
            ]["survivor_generator_conjugators"]
            for index in sorted(survivors[signs]):
                ws = conjugator_rows[index]
                images = candidate_images(signs, ws)
                candidate_key = (signs, index)
                tested += 1
                all_pairs = True
                candidate_orientation = {}
                for source_component in (1, 2, 3):
                    target_component = source_component % 3 + 1
                    source = pairs[source_component]
                    target = pairs[target_component]
                    epsilon = signs[source_component - 1]

                    # The same conjugator is forced by the meridian lift:
                    # phi(q_s) w_i q_t^-1.
                    z = mul(substitute(source["q"], images),
                            tuple(ws[source_component - 1]),
                            inv(target["q"]))

                    mapped_meridian = substitute(source["meridian"], images)
                    target_meridian_word = target["meridian"] if epsilon == 1 else inv(target["meridian"])
                    target_meridian = mul(z, target_meridian_word, inv(z))
                    assert mapped_meridian == target_meridian, (
                        prime, candidate_key, source_component, mapped_meridian, target_meridian
                    )

                    mapped_longitude = substitute(source["longitude"], images)
                    accepted_delta = []
                    for delta in (1, -1):
                        target_longitude = target["longitude"]
                        if delta == -1:
                            target_longitude = inv(target_longitude)
                        defect = mul(mapped_longitude,
                                    inv(mul(z, target_longitude, inv(z))))
                        if in_module(defect, module, prime):
                            accepted_delta.append(delta)
                    if accepted_delta:
                        assert accepted_delta == [epsilon], (
                            prime, candidate_key, source_component, epsilon, accepted_delta
                        )
                        pair_passes[source_component] += 1
                        candidate_orientation[str(source_component)] = accepted_delta
                        category = ("both" if len(accepted_delta) == 2 else
                                    "+1_only" if accepted_delta[0] == 1 else "-1_only")
                        orientation_option_counts[source_component][category] += 1
                    else:
                        all_pairs = False
                        if len(failures) < 100:
                            failures.append({
                                "signs": list(signs),
                                "candidate_index_in_stage582": index,
                                "source_component": source_component,
                                "target_component": target_component,
                                "reason": "neither longitude orientation lies in the degree-five Magnus normal-closure module"
                            })
                if all_pairs:
                    all_three_pass += 1
                    prime_candidate_pass.add(candidate_key)
                    orientation_patterns[str(candidate_key)] = candidate_orientation

        assert tested == 612
        prime_results[str(prime)] = {
            "normal_module_rank": len(module),
            "degree_3_to_4_projection_rank": len(projected),
            "candidates_tested": tested,
            "peripheral_pairs_passing": pair_passes,
            "longitude_orientation_option_counts_by_source_component": {
                str(component): counts
                for component, counts in orientation_option_counts.items()
            },
            "candidates_passing_all_three_peripheral_pairs": all_three_pass,
            "candidate_pass_set_size": len(prime_candidate_pass),
            "first_obstruction_witnesses": failures
        }
        per_candidate_results[str(prime)] = prime_candidate_pass

    common = set.intersection(*(per_candidate_results[p] for p in map(str, PRIMES)))
    union = set.union(*(per_candidate_results[p] for p in map(str, PRIMES)))
    all_candidates = {
        (signs, index)
        for signs, indices in survivors.items()
        for index in indices
    }
    assert len(all_candidates) == 612
    payload = {
        "stage": "583-W",
        "status": "degree_five_peripheral_longitude_obstruction_audit",
        "method": (
            "For each of the 612 S5 survivors, transport the three globally "
            "marked based meridian-longitude pairs. The conjugator is forced "
            "by the exact based meridian words. Test both possible signs of "
            "the target preferred longitude modulo the complete degree-five "
            "Magnus normal-closure module."
        ),
        "peripheral_marking": {
            "source_certificates": [
                "certificados/borromean_stage448_simultaneous_peripheral_normalization.json",
                "certificados/borromean_stage449_simultaneous_peripheral_normalization_boundary3.json",
                "certificados/borromean_stage450_simultaneous_peripheral_normalization_boundary2.json",
                "certificados/borromean_stage451_peripheral_synthesis_audit.json"
            ],
            "boundary_to_wirtinger_component": {
                "boundary_1": "m2",
                "boundary_2": "m1",
                "boundary_3": "m3"
            },
            "longitude_convention": "The target preferred longitude words use the inverse orientation convention recorded in Stages 327 and 451.",
            "based_meridian_normalization": "For boundaries 1 and 3, use the shear-corrected normalized meridian q*m_i*q^-1; boundary 2 has meridian m1 exactly.",
            "common_conjugator": "z = phi(q_source) * w_i * q_target^-1, forced by the exact meridian image."
        },
        "candidate_family": stage582["candidate_family"],
        "candidate_count": 612,
        "prime_results": prime_results,
        "primes": list(PRIMES),
        "orientation_coherence": {
            "longitude_sign_equals_meridian_sign_for_every_candidate_and_component": True,
            "meaning": "For each source component i, the only accepted target preferred-longitude sign is epsilon_i, the same sign used by the meridian image.",
            "checks_per_prime": 612 * 3
        },
        "cross_prime_reconciliation": {
            "candidates_passing_all_three_pairs_in_every_prime": len(common),
            "candidates_passing_all_three_pairs_in_at_least_one_prime": len(union),
            "same_candidate_set_in_all_four_primes": all(
                per_candidate_results[str(PRIMES[0])] == per_candidate_results[str(p)]
                for p in PRIMES[1:]
            )
        },
        "interpretation": [
            "A candidate failing this test has a rigorous obstruction to preserving the marked peripheral longitude in the tested degree-five nilpotent quotient, for the specified cyclic component permutation and forced meridian conjugators.",
            "Passing is only a necessary condition in the finite nilpotent quotient and does not prove membership in the full normal closure.",
            "Both target longitude signs were tested; the unique surviving sign equals the meridian sign on each torus. This is still a finite-quotient necessary condition, not an integral peripheral conjugacy proof.",
            "The 18 non-surjective free-group endomorphisms are retained in the 612-candidate family; they are not automatically group automorphisms.",
            "No ambient homeomorphism or isotopy is constructed."
        ],
        "limitations": [
            "Only the cyclic component permutation m_i -> m_(i+1) is tested, as prescribed by the candidate family.",
            "The peripheral words are algebraically marked by the existing certificates; this is not a new geometric base-path construction.",
            "The finite Magnus quotient is a necessary obstruction, not a complete decision procedure for the full normal closure.",
            "No assertion of geometric realization is made."
        ]
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print("Stage 583-W: PASS")
    print(json.dumps({
        "candidates_tested": 612,
        "common_pass_all_primes": len(common),
        "pass_at_least_one_prime": len(union),
        "same_set_all_primes": payload["cross_prime_reconciliation"]["same_candidate_set_in_all_four_primes"],
        "per_prime": {
            p: {
                "all_three_pairs": prime_results[p]["candidates_passing_all_three_peripheral_pairs"],
                "pair_passes": prime_results[p]["peripheral_pairs_passing"]
            } for p in map(str, PRIMES)
        }
    }, indent=2))


if __name__ == "__main__":
    main()
