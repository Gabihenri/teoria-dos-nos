#!/usr/bin/env python3
"""Stage 583-BL: explicit F5 coordinates for every candidate Fox vector."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import borromean_stage583bk_f5_fox_module as bk

OUT = ROOT / "certificados/borromean_stage583bl_constructive_fox_coordinates.json"
P = 5
D = bk.D

def generator_pairs():
    ident = bk.IDENTITY
    adjacent = []
    for i in range(4):
        p = list(ident)
        p[i], p[i+1] = p[i+1], p[i]
        adjacent.append(tuple(p))
    return ([(p, ident) for p in adjacent] +
            [(ident, p) for p in adjacent])

def decompose(basis, vector):
    v = {k: x % P for k, x in vector.items() if x % P}
    coeff = {}
    while v:
        pivot = min(v)
        row = basis.get(pivot)
        if row is None:
            return None, pivot
        q = v[pivot]
        coeff[pivot] = (coeff.get(pivot, 0) + q) % P
        for k, x in row.items():
            y = (v.get(k, 0) - q*x) % P
            if y:
                v[k] = y
            else:
                v.pop(k, None)
    return {p:c for p,c in sorted(coeff.items()) if c}, None

def dot(a, b):
    if len(a) > len(b):
        a,b=b,a
    return sum(x*b.get(k,0) for k,x in a.items()) % P

def dual_nullspace(basis):
    pivots = sorted(basis)
    pivot_set = set(pivots)
    free = [i for i in range(D) if i not in pivot_set]
    dual = []
    for f in free:
        y = {f:1}
        for p in reversed(pivots):
            row = basis[p]
            value = -sum(x*y.get(k,0) for k,x in row.items() if k != p)
            value %= P
            if value:
                y[p] = value
        assert all(dot(row,y) == 0 for row in basis.values())
        dual.append(y)
    return dual

def main():
    candidates = bk.read_candidates()
    ident = (bk.IDENTITY, bk.IDENTITY)
    relator_blocks = []
    for word in bk.RELATORS:
        blocks, endpoint = bk.fox_blocks(word)
        assert endpoint == ident
        bk.check_fundamental_identity(word, blocks, endpoint)
        relator_blocks.append(blocks)

    low, high, closure_rows = bk.build_bases(relator_blocks, generator_pairs())
    assert len(low) == len(high) == 296

    decompositions = {}
    nonzero_total = 0
    max_terms = 0
    word_checks = 0
    input_hash = hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()
    for key, words in sorted(candidates.items()):
        for wi, word in enumerate(words, 1):
            blocks, endpoint = bk.fox_blocks(word)
            assert endpoint == ident, (key, wi, endpoint)
            bk.check_fundamental_identity(word, blocks, endpoint)
            vector = bk.flatten_blocks(blocks)
            coeff, missing = decompose(low, vector)
            assert coeff is not None, (key, wi, missing)
            rebuilt = {}
            for pivot, scalar in coeff.items():
                for k, value in low[pivot].items():
                    rebuilt[k] = (rebuilt.get(k,0) + scalar*value) % P
                    if rebuilt[k] == 0:
                        del rebuilt[k]
            assert rebuilt == vector, (key, wi, "reconstruction mismatch")
            name = f"{key[0]}:{key[1]}:R{wi}"
            decompositions[name] = [[p,c] for p,c in coeff.items()]
            nonzero_total += len(coeff)
            max_terms = max(max_terms, len(coeff))
            word_checks += 1

    dual = dual_nullspace(low)
    assert len(dual) == D-len(low) == 1579
    assert all(dot(row,y) == 0 for row in low.values() for y in dual)

    basis_digest = hashlib.sha256(json.dumps(
        {str(p):sorted(row.items()) for p,row in sorted(low.items())},
        separators=(",",":")).encode()).hexdigest()
    result = {
      "stage":"583-BL", "field":"F5", "group":"S5 x S5",
      "representation":"faithful permutation action on 25 ordered pairs",
      "fox_ambient_dimension":D, "fox_submodule_rank":len(low),
      "quotient_dimension":D-len(low), "independent_reverse_pivot_rank":len(high),
      "invariant_closure_rows_processed":closure_rows,
      "candidate_map_count":len(candidates), "candidate_word_count":word_checks,
      "all_candidate_vectors_constructively_reconstructed":True,
      "total_nonzero_echelon_coefficients":nonzero_total,
      "maximum_echelon_terms_for_one_word":max_terms,
      "dual_annihilator_dimension":len(dual),
      "dual_annihilator_checks":len(low)*len(dual),
      "input_sha256":input_hash, "echelon_basis_sha256":basis_digest,
      "coordinate_certificates":decompositions,
      "interpretation":"Every candidate Fox vector is explicitly a linear combination of the 296 echelon basis vectors spanning the translated relator Fox submodule. This certifies Fox-submodule membership only, not membership in the normal closure."
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({k:result[k] for k in (
      "fox_ambient_dimension","fox_submodule_rank","quotient_dimension",
      "candidate_map_count","candidate_word_count","all_candidate_vectors_constructively_reconstructed",
      "total_nonzero_echelon_coefficients","maximum_echelon_terms_for_one_word",
      "dual_annihilator_dimension","input_sha256","echelon_basis_sha256")}, sort_keys=True))

if __name__ == "__main__":
    main()
