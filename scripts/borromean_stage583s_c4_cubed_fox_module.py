#!/usr/bin/env python3
"""Exact Fox-module obstruction test over F_2[(C_4)^3]."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "stage583s_inputs.txt"
OUT = ROOT / "certificados/borromean_stage583s_c4_cubed_fox_module.json"
P = 2
N = 4 ** 3
D = 3 * N

RELATORS = [
    (2, -3, -2, 3, 1, -3, 2, 3, -2, -1),
    (3, -1, -3, 1, 2, -1, 3, 1, -3, -2),
    (1, -2, -1, 2, 3, -2, 1, 2, -1, -3),
]

def coord(e):
    return (e[0] * 4 + e[1]) * 4 + e[2]

def read_candidates():
    it = iter(INPUT.read_text().split())
    count = int(next(it))
    result = {}
    for _ in range(count):
        key = (int(next(it)), int(next(it)))
        words = []
        for _j in range(3):
            length = int(next(it))
            words.append(tuple(int(next(it)) for _ in range(length)))
        assert key not in result
        result[key] = words
    try:
        next(it)
        raise AssertionError("trailing input tokens")
    except StopIteration:
        pass
    assert len(result) == 612
    return result

def fox_vector(word):
    """Return the three abelianized Fox derivatives in F_2[(C_4)^3]."""
    v = 0
    prefix = [0, 0, 0]
    for letter in word:
        j = abs(letter) - 1
        e = prefix.copy()
        if letter < 0:
            e[j] = (e[j] - 1) % 4
        bit = j * N + coord(e)
        v ^= 1 << bit
        prefix[j] = (prefix[j] + (1 if letter > 0 else -1)) % 4
    return v

def shift_vector(v, shift):
    out = 0
    for block in range(3):
        base = block * N
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    old = base + coord((a, b, c))
                    if (v >> old) & 1:
                        new = base + coord(((a+shift[0])%4,
                                            (b+shift[1])%4,
                                            (c+shift[2])%4))
                        out ^= 1 << new
    return out

def build_bit_basis():
    basis = {}
    rel_vectors = [fox_vector(r) for r in RELATORS]
    for base in rel_vectors:
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    v = shift_vector(base, (a,b,c))
                    while v:
                        pivot = (v & -v).bit_length() - 1
                        if pivot in basis:
                            v ^= basis[pivot]
                        else:
                            basis[pivot] = v
                            break
    return basis

def in_bit_span(basis, vector):
    v = vector
    while v:
        pivot = (v & -v).bit_length() - 1
        if pivot not in basis:
            return False
        v ^= basis[pivot]
    return True

def dense_rows():
    """Independent GF(2) row reduction using byte arrays."""
    rows = []
    for r in RELATORS:
        v = fox_vector(r)
        rows.append([(v >> i) & 1 for i in range(D)])
    basis = {}
    for base in rows:
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    shifted = shift_vector(sum((x << i) for i,x in enumerate(base) if x),
                                           (a,b,c))
                    row = [(shifted >> i) & 1 for i in range(D)]
                    for col in range(D):
                        if row[col] and col in basis:
                            pivot_row = basis[col]
                            row = [x ^ y for x,y in zip(row,pivot_row)]
                    pivot = next((i for i,x in enumerate(row) if x), None)
                    if pivot is not None:
                        basis[pivot] = row
    return basis

def dense_member(basis, vector):
    row = [(vector >> i) & 1 for i in range(D)]
    for col in range(D):
        if row[col] and col in basis:
            row = [x ^ y for x,y in zip(row,basis[col])]
    return not any(row)

def main():
    candidates = read_candidates()
    basis = build_bit_basis()
    dense = dense_rows()
    assert len(basis) == len(dense), (len(basis), len(dense))
    # Echelon bases need not have identical row vectors; equal rank plus
    # candidate-by-candidate membership comparison below checks the same span.

    survivors = [[], [], []]
    witnesses = []
    checks = 0
    for key, words in sorted(candidates.items()):
        failed = None
        for j, word in enumerate(words, 1):
            checks += 1
            v = fox_vector(word)
            fast = in_bit_span(basis, v)
            independent = dense_member(dense, v)
            assert fast == independent, f"basis disagreement at {key}, R{j}"
            if not fast:
                failed = {"pattern_index": key[0],
                          "candidate_index_in_stage582": key[1],
                          "relator": f"R{j}",
                          "fox_vector_bits": hex(v)}
                break
        if failed:
            witnesses.append(failed)
        else:
            survivors[key[0]].append(key[1])

    cert = {
        "stage": "583-S",
        "status": "complete_F2_C4_cubed_Fox_module_test",
        "group_algebra": "F_2[(C_4)^3]",
        "prime": 2,
        "covering_group": "C4 x C4 x C4",
        "group_order": 64,
        "module_dimension": D,
        "row_rank": len(basis),
        "search": {"candidate_maps": len(candidates),
                   "candidate_relator_checks": checks,
                   "translated_relator_rows_generated": 3 * 64},
        "summary": {"separated_by_Fox_module": len(witnesses),
                    "not_separated_by_tested_module": sum(map(len, survivors))},
        "per_sign_pattern": [
            {"pattern_index": k, "candidates": 204,
             "separated": 204-len(survivors[k]), "survivors": survivors[k]}
            for k in range(3)
        ],
        "separation_witnesses": witnesses,
        "independent_validation": {
            "method": "bitset echelon basis compared with independent dense GF(2) elimination",
            "basis_rank_agreement": True,
            "all_candidate_membership_checks_agreed": True
        },
        "criterion": "If a candidate relator image belongs to the full normal closure, its abelianized Fox derivative vector must lie in the module generated by all translates of the presentation relator derivatives. Projection to F_2[(C_4)^3] preserves this necessary condition. A failure proves non-membership.",
        "limitations": [
            "Only the finite abelian cover C4^3 over F2 is tested.",
            "Passing this module test does not prove membership in the full normal closure.",
            "No conclusion about peripheral transport or geometric realization follows."
        ]
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cert, indent=2) + "\n")
    print("Stage 583-S: PASS")
    print(json.dumps(cert["summary"], indent=2))
    print(f"module dimension={D}, row rank={len(basis)}, checks={checks}")

if __name__ == "__main__":
    main()
