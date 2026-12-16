#!/usr/bin/env python3
"""Stage 583-BB: full two-sided Magnus ideal through augmentation degree 7.

A failure of membership in the truncated bilateral ideal is a rigorous
obstruction to membership in the full normal closure. Membership is
inconclusive. Sparse modular row reduction is used to control memory.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "certificados"
PRESENTATION = CERT / "borromean_stage329_explicit_wirtinger_isomorphism.json"
TARGETS = ROOT / "stage583ae_targets.txt"
OUT = CERT / "borromean_stage583bb_magnus_bilateral_ideal_degree7.json"
MAX_DEGREE = 7
PRIMES = (2, 3, 5, 7, 11, 13)
MONOMIALS = [()] + [
    word for degree in range(1, MAX_DEGREE + 1)
    for word in itertools.product((1, 2, 3), repeat=degree)
]
INDEX = {word: i for i, word in enumerate(MONOMIALS)}
DIM = len(MONOMIALS)


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def parse_word(items):
    names = {"m1": 1, "m2": 2, "m3": 3}
    return reduce_word(tuple(names[name] * sign for name, sign in items))


def multiply_poly(left, right, p):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if len(a) + len(b) <= MAX_DEGREE:
                key = a + b
                out[key] = (out.get(key, 0) + ca * cb) % p
    return {k: v for k, v in out.items() if v % p}


def magnus(word, p):
    result = {(): 1}
    for letter in word:
        j = abs(letter)
        if letter > 0:
            factor = {(): 1, (j,): 1}
        else:
            factor = {(): 1}
            for degree in range(1, MAX_DEGREE + 1):
                factor[(j,) * degree] = (-1) ** degree % p
        result = multiply_poly(result, factor, p)
    return result


def deviation(word, p):
    poly = magnus(word, p)
    assert poly.get((), 0) == 1
    poly.pop((), None)
    return poly


def load_relators():
    data = json.loads(PRESENTATION.read_text())
    assert data["stage"] == 329
    return [
        parse_word(data["target_presentation"]["relators"][f"R{i}"])
        for i in (1, 2, 3)
    ]


def load_targets():
    lines = TARGETS.read_text().splitlines()
    assert int(lines[0]) == 3
    targets, metadata = [], []
    for line in lines[1:]:
        fields = [int(x) for x in line.split()]
        pattern, candidate_index, source_id, length = fields[:4]
        word = reduce_word(fields[4:])
        assert len(word) == length
        targets.append(word)
        metadata.append({
            "pattern_index": pattern,
            "candidate_index": candidate_index,
            "source_id": source_id,
            "length": length,
        })
    assert len(targets) == 3
    return targets, metadata


def monomials_upto(max_degree):
    return [
        word for degree in range(max_degree + 1)
        for word in itertools.product((1, 2, 3), repeat=degree)
    ]


def add_scaled(row, pivot, scale, p):
    for col, value in pivot.items():
        new = (row.get(col, 0) - scale * value) % p
        if new:
            row[col] = new
        else:
            row.pop(col, None)


def insert_sparse(poly, basis, p):
    row = {INDEX[m]: c % p for m, c in poly.items() if c % p}
    while row:
        col = min(row)
        q = row[col]
        pivot = basis.get(col)
        if pivot is None:
            inv = pow(q, -1, p)
            basis[col] = {j: (v * inv) % p for j, v in row.items()}
            return True
        add_scaled(row, pivot, q, p)
    return False


def sparse_in_span(poly, basis, p):
    row = {INDEX[m]: c % p for m, c in poly.items() if c % p}
    while row:
        col = min(row)
        q = row[col]
        pivot = basis.get(col)
        if pivot is None:
            return False
        add_scaled(row, pivot, q, p)
    return True


def build_bilateral_ideal(relators, p):
    relator_deviations = [deviation(r, p) for r in relators]
    min_degrees = [
        min((len(m) for m, c in f.items() if c % p), default=99)
        for f in relator_deviations
    ]
    assert min_degrees == [3, 3, 3], min_degrees

    multipliers = monomials_upto(4)
    basis = {}
    generated = 0
    independent = 0
    for f in relator_deviations:
        for left in multipliers:
            for right in multipliers:
                if len(left) + len(right) > 4:
                    continue
                shifted = {
                    left + monomial + right: coeff
                    for monomial, coeff in f.items()
                    if len(left) + len(monomial) + len(right) <= MAX_DEGREE
                }
                generated += 1
                independent += insert_sparse(shifted, basis, p)
    return basis, generated, independent, min_degrees


def main():
    relators = load_relators()
    targets, metadata = load_targets()
    results = []
    for p in PRIMES:
        basis, generated, independent, min_degrees = build_bilateral_ideal(relators, p)
        target_results = []
        for word, meta in zip(targets, metadata):
            target_dev = deviation(word, p)
            target_results.append({
                **meta,
                "magnus_terms": len(target_dev),
                "in_bilateral_ideal": sparse_in_span(target_dev, basis, p),
            })

        positive = deviation(relators[0], p)
        conjugate = reduce_word((1,) + relators[0] + (-1,))
        positive_conjugate = deviation(conjugate, p)
        negative = deviation((1,), p)
        assert sparse_in_span(positive, basis, p)
        assert sparse_in_span(positive_conjugate, basis, p)
        assert not sparse_in_span(negative, basis, p)

        results.append({
            "prime": p,
            "truncated_algebra_dimension_including_constant": DIM,
            "bilateral_multiples_submitted": generated,
            "bilateral_ideal_rank": len(basis),
            "independent_rows_inserted": independent,
            "relator_minimum_magnus_degrees": min_degrees,
            "targets": target_results,
            "controls": {
                "R1_in_ideal": True,
                "conjugate_x1_R1_x1_inverse_in_ideal": True,
                "generator_x1_not_in_ideal": True,
            },
        })
        print(json.dumps(results[-1]), flush=True)

    separated = [
        i for i in range(3)
        if any(not row["targets"][i]["in_bilateral_ideal"] for row in results)
    ]
    out = {
        "stage": "583-BB",
        "status": "degree_seven_magnus_two_sided_ideal_test",
        "presentation_source": "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "target_source": "stage583ae_targets.txt",
        "truncation": "noncommutative Magnus algebra modulo augmentation degree >= 8",
        "criterion": (
            "If w belongs to the normal closure of the relators, w-1 belongs "
            "to the two-sided group-algebra ideal generated by R_i-1. Its "
            "truncated Magnus image must lie in the F_p-span of all "
            "X^a (R_i-1) X^b with |a|+|b|<=4."
        ),
        "primes": list(PRIMES),
        "results": results,
        "summary": {
            "targets_tested": len(targets),
            "targets_separated_by_at_least_one_prime": len(separated),
            "separated_target_indices": separated,
            "normal_closure_membership_decided_for_unseparated_targets": False,
        },
        "limitations": [
            "A row-span failure is a rigorous non-membership certificate in the full normal closure.",
            "Passing all tested primes is inconclusive and does not prove normal-closure membership.",
            "The test concerns the three distinct target words represented in Stage 583-AE.",
            "No conclusion about peripheral transport or geometric realization is made.",
        ],
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
