#!/usr/bin/env python3
"""Stage 583-V: complete normal-closure Magnus module through degree five.

The relators start in augmentation degree three. Modulo terms of degree >=6,
products of two relator deviations vanish, so the image of the normal closure
is the F_p-linear span of all conjugates. We compute that span by closing the
three Magnus relator vectors under conjugation by each free generator and its
inverse. This is the full degree-3-to-5 linearized normal-closure image, not
the truncated list of first commutators used in lower-degree hand formulas.
"""
import itertools
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "certificados"
STAGE329 = CERT / "borromean_stage329_explicit_wirtinger_isomorphism.json"
STAGE582 = Path("stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json")
STAGE583F = Path("stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json")
OUT = CERT / "borromean_stage583v_magnus_degree5_normal_closure.json"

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
DEGREE_FOUR_DIMENSION = 3**3 + 3**4


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def parse_word(items):
    names = {"m1": 1, "m2": 2, "m3": 3}
    return reduce_word(tuple(names[name] * sign for name, sign in items))


def substitute(word, images):
    result = []
    for letter in word:
        image = images[abs(letter)]
        result.extend(image if letter > 0 else inverse_word(image))
    return reduce_word(result)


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
        result = [
            (x - coefficient * y) % prime
            for x, y in zip(result, pivot)
        ]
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
    conjugated = multiply(multiply(left, devectorize(vector), prime), right, prime)
    return vectorize(conjugated, prime)


def normal_closure_module(relators, prime):
    """Compute the complete linear span of all relator conjugates mod degree 6."""
    basis = {}
    queue = deque()
    for relator in relators:
        expansion = magnus(relator, prime)
        assert expansion.get((), 0) == 1
        assert all(not any(len(word) == degree for word in expansion)
                   for degree in (1, 2))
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

    # A fixed-point audit: the computed span is invariant under all six actions.
    for vector in basis.values():
        for generator in (1, 2, 3):
            for sign in (1, -1):
                conjugated = conjugate_vector(vector, generator, sign, prime)
                _, pivot = reduce_vector(conjugated, basis, prime)
                assert pivot is None
    return basis


def candidate_images(signs, conjugators):
    return {
        i: reduce_word(
            tuple(conjugators[i - 1]) +
            ((i % 3 + 1) * signs[i - 1],) +
            inverse_word(tuple(conjugators[i - 1]))
        )
        for i in (1, 2, 3)
    }


def test_candidate(relators, images, basis, prime):
    for relator_index, relator in enumerate(relators, 1):
        image_word = substitute(relator, images)
        expansion = magnus(image_word, prime)
        assert expansion.get((), 0) == 1
        assert all(not any(len(word) == degree for word in expansion)
                   for degree in (1, 2))
        vector = vectorize(expansion, prime)
        _, pivot = reduce_vector(vector, basis, prime)
        if pivot is not None:
            return False, relator_index
    return True, None


def projected_rank(basis, prime):
    projected = {}
    for vector in basis.values():
        insert_vector(vector[:DEGREE_FOUR_DIMENSION], projected, prime)
    return len(projected)


def main():
    stage329 = json.loads(STAGE329.read_text())
    stage582 = json.loads(STAGE582.read_text())
    stage583f = json.loads(STAGE583F.read_text())
    assert stage329["stage"] == 329
    assert stage582["stage"] == 582
    assert stage583f["stage"] == "583-F"

    relators = [
        parse_word(stage329["target_presentation"]["relators"][f"R{i}"])
        for i in (1, 2, 3)
    ]
    expected_signs = [tuple(item["signs"]) for item in stage582["per_sign_pattern"]]
    s5_survivors = {
        tuple(item["signs"]): set(item["survivor_candidate_indices_in_stage582"])
        for item in stage583f["per_sign_pattern"]
    }
    assert expected_signs == list(s5_survivors)
    assert sum(len(indices) for indices in s5_survivors.values()) == 612

    prime_results = {}
    common_survivor_sets = {}
    for prime in PRIMES:
        basis = normal_closure_module(relators, prime)
        rank = len(basis)
        assert rank == 26, (prime, rank)
        degree_four_projection_rank = projected_rank(basis, prime)
        assert degree_four_projection_rank == 8, (prime, degree_four_projection_rank)

        per_pattern = []
        survivor_set = set()
        total_checks = 0
        for pattern in stage582["per_sign_pattern"]:
            signs = tuple(pattern["signs"])
            conjugators = pattern["survivor_generator_conjugators"]
            passed = []
            failures = []
            for candidate_index in sorted(s5_survivors[signs]):
                images = candidate_images(signs, conjugators[candidate_index])
                success, failed_relator = test_candidate(relators, images, basis, prime)
                total_checks += 3
                if success:
                    passed.append(candidate_index)
                    survivor_set.add((signs, candidate_index))
                else:
                    failures.append({
                        "candidate_index_in_stage582": candidate_index,
                        "first_obstructing_relator": f"R{failed_relator}"
                    })
            per_pattern.append({
                "signs": list(signs),
                "s5_candidates": len(s5_survivors[signs]),
                "passing": len(passed),
                "obstructed": len(failures),
                "passing_candidate_indices": passed,
                "obstruction_witnesses": failures
            })
        assert total_checks == 1836
        assert sum(item["passing"] for item in per_pattern) == 612
        assert all(item["obstructed"] == 0 for item in per_pattern)
        prime_results[str(prime)] = {
            "normal_closure_module_rank_degrees_3_to_5": rank,
            "projected_degree_3_to_4_rank": degree_four_projection_rank,
            "candidates_tested": 612,
            "relator_image_checks": total_checks,
            "passing": 612,
            "obstructed": 0,
            "per_sign_pattern": per_pattern,
            "module_invariance_under_six_generator_actions": True
        }
        common_survivor_sets[prime] = survivor_set

    reference = common_survivor_sets[PRIMES[0]]
    for prime in PRIMES[1:]:
        assert common_survivor_sets[prime] == reference
    assert len(reference) == 612

    payload = {
        "stage": "583-V",
        "status": "complete_degree_five_normal_closure_magnus_audit",
        "method": (
            "Truncated noncommutative Magnus expansion through degree five; "
            "compute the full F_p-linear span of all relator conjugates by "
            "closing under conjugation by each free generator and inverse."
        ),
        "truncation": "augmentation terms of degree >=6 discarded",
        "mathematical_basis": {
            "relators_begin_in_degree": 3,
            "product_of_two_relator_deviations_begins_in_degree": 6,
            "therefore_normal_closure_image_is_additive_through_degree_5": True,
            "conjugation_closure_generators": [
                "m1", "m1^-1", "m2", "m2^-1", "m3", "m3^-1"
            ],
            "closure_is_checked_to_be_invariant": True,
            "vector_dimension": VECTOR_DIMENSION,
            "degree_3_to_4_projection_dimension": DEGREE_FOUR_DIMENSION
        },
        "inputs": [
            "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
            "borromean_stage582_s4_conjugated_candidate_filter.json",
            "borromean_stage583f_s5_finite_quotient_obstruction.json"
        ],
        "candidate_family": stage582["candidate_family"],
        "s5_survivors": 612,
        "prime_results": prime_results,
        "primes": list(PRIMES),
        "conclusion": (
            "All 612 candidates surviving Stage 583-F also pass the complete "
            "degree-five Magnus normal-closure necessary condition over all "
            "four prime fields. No additional degree-five obstruction was found."
        ),
        "limitations": [
            "Passing the truncated Magnus condition is necessary, not sufficient, for membership in the full normal closure.",
            "No candidate is thereby proved to induce an automorphism of the Borromean group.",
            "No peripheral preservation, homeomorphism, isotopy, or geometric realization is certified.",
            "The result concerns the algebraic presentation and candidate maps only."
        ]
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print("Stage 583-V: PASS")
    print(json.dumps({
        "candidates_tested": 612,
        "passing_each_prime": 612,
        "obstructed_each_prime": 0,
        "primes": list(PRIMES),
        "module_ranks": {prime: prime_results[str(prime)]["normal_closure_module_rank_degrees_3_to_5"] for prime in PRIMES},
        "degree_four_projection_ranks": {prime: prime_results[str(prime)]["projected_degree_3_to_4_rank"] for prime in PRIMES},
        "relator_image_checks_per_prime": 1836
    }, indent=2))


if __name__ == "__main__":
    main()
