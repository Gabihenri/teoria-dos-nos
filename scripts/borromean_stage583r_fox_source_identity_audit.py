#!/usr/bin/env python3
"""Independent source/identity audit for the Stage 583-Q Fox-module input."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
INPUT = ROOT / "stage583q_inputs.txt"
CERT = ROOT / "stage583q_artifact/borromean_stage583q_fox_module_obstructions.json"

EXPECTED = [
    (2, -3, -2, 3, 1, -3, 2, 3, -2, -1),
    (3, -1, -3, 1, 2, -1, 3, 1, -3, -2),
    (1, -2, -1, 2, 3, -2, 1, 2, -1, -3),
]

def parse_source(items):
    labels = {"m1": 1, "m2": 2, "m3": 3}
    return tuple(labels[g] * int(e) for g, e in items)

def read_candidates(path):
    tokens = iter(path.read_text().split())
    n = int(next(tokens))
    out = {}
    for _ in range(n):
        key = (int(next(tokens)), int(next(tokens)))
        words = []
        for _j in range(3):
            length = int(next(tokens))
            words.append(tuple(int(next(tokens)) for _ in range(length)))
        assert key not in out, f"duplicate candidate key {key}"
        out[key] = words
    try:
        next(tokens)
        raise AssertionError("unexpected trailing tokens in candidate input")
    except StopIteration:
        pass
    return out

def exp_vector(word):
    e = [0, 0, 0]
    for letter in word:
        e[abs(letter)-1] += 1 if letter > 0 else -1
    return tuple(e)

def add_term(poly, exponent, coefficient):
    if not coefficient:
        return
    exponent = tuple(exponent)
    value = poly.get(exponent, 0) + coefficient
    if value:
        poly[exponent] = value
    else:
        poly.pop(exponent, None)

def fox_derivatives(word):
    """Left Fox derivatives in Z[Z^3], using the abelianized prefix."""
    derivs = [dict(), dict(), dict()]
    prefix = [0, 0, 0]
    for letter in word:
        j = abs(letter) - 1
        if letter > 0:
            add_term(derivs[j], prefix, 1)
            prefix[j] += 1
        else:
            before = prefix.copy()
            before[j] -= 1
            add_term(derivs[j], before, -1)
            prefix[j] -= 1
    return derivs, tuple(prefix)

def check_fundamental_identity(word):
    derivs, endpoint = fox_derivatives(word)
    # Sum_j (d w / d x_j) (x_j - 1) = w - 1 in Z[Z^3].
    lhs = {}
    for j, derivative in enumerate(derivs):
        for exponent, coefficient in derivative.items():
            shifted = list(exponent)
            shifted[j] += 1
            add_term(lhs, shifted, coefficient)
            add_term(lhs, exponent, -coefficient)
    rhs = {}
    add_term(rhs, endpoint, 1)
    add_term(rhs, (0, 0, 0), -1)
    assert lhs == rhs, f"Fox fundamental identity failed for {word}"
    return endpoint, len(lhs)

def main():
    base = json.loads(BASE.read_text())
    source = [parse_source(base["target_presentation"]["relators"][f"R{i}"])
              for i in (1, 2, 3)]
    assert source == EXPECTED, (
        "C++/historical Fox relator constants differ from Stage 329 source: "
        f"{source!r}"
    )
    assert base["target_presentation"]["generators"] == ["m1", "m2", "m3"]

    candidates = read_candidates(INPUT)
    assert len(candidates) == 612
    assert sorted(k[0] for k in candidates) == [0]*204 + [1]*204 + [2]*204

    source_terms = 0
    for i, relator in enumerate(source, 1):
        endpoint, support = check_fundamental_identity(relator)
        assert endpoint == (0, 0, 0), f"R{i} is not in the commutator subgroup"
        source_terms += support

    candidate_terms = 0
    for key, words in candidates.items():
        assert len(words) == 3
        for j, word in enumerate(words, 1):
            endpoint, support = check_fundamental_identity(word)
            assert endpoint == (0, 0, 0), (
                f"candidate {key}, image R{j} has nonzero abelianization {endpoint}"
            )
            candidate_terms += support

    cert = json.loads(CERT.read_text())
    assert cert["stage"] == "583-Q"
    assert cert["status"] == "complete_finite_abelian_cover_Fox_module_obstruction_test"
    assert cert["primes"] == [2, 3, 5]
    assert cert["module_dimensions"] == [24, 81, 375]
    assert cert["row_ranks"] == [5, 28, 176]
    assert cert["search"]["candidate_maps"] == 612
    assert cert["search"]["candidate_relator_checks"] == 5508
    assert cert["summary"]["separated_by_Fox_module"] == 0
    assert cert["summary"]["not_separated_by_tested_modules"] == 612
    assert cert["separation_witnesses"] == []
    assert [len(p["survivors"]) for p in cert["per_sign_pattern"]] == [204, 204, 204]

    print("Stage 583-R source/identity audit: PASS")
    print(f"Source relators checked: {len(source)}")
    print(f"Candidate relator images checked: {len(candidates)*3}")
    print(f"Exact Fox fundamental identities checked: {len(source)+len(candidates)*3}")
    print(f"Nonzero abelianization failures: 0")
    print(f"Stage 583-Q certificate reconciled: 612/612 candidates, 5,508 module checks")

if __name__ == "__main__":
    main()
