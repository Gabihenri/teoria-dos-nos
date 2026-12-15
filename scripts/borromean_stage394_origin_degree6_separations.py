#!/usr/bin/env python3
"""Stage 394: degree-six source of the new residual classes."""
import json
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ as SYMPY_QQ

ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C = ROOT / "certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV = ROOT / "certificados/borromean_stage393_residual_quotients_degree6.json"
OUT = ROOT / "certificados/borromean_stage394_origin_degree6_separations.json"
N = 6
ALPH = "012"

def add(d, k, v):
    d[k] = d.get(k, Q(0)) + v
    if not d[k]:
        del d[k]

def mul(a, b):
    z = {}
    for x, c in a.items():
        for y, e in b.items():
            if len(x) + len(y) <= N:
                add(z, x + y, c * e)
    return z

def expword(word):
    p = {"": Q(1)}
    for g, e in word:
        f = {"": Q(1)}
        for n in range(1, N + 1):
            f[str(g) * n] = Q(e**n, factorial(n))
        p = mul(p, f)
    return p

def invword(w):
    return [(g, -e) for g, e in reversed(w)]

def parse_words():
    w = json.loads(W.read_text())
    c = json.loads(C.read_text())
    wr = w["target_presentation"]["relators"]
    cr = {n: [[g.replace("x", "m"), e] for g, e in v]
          for n, v in c["borromean_filling"]["closure_relators"].items()}
    return {**wr, **cr}

def group_series(word):
    return expword([(str(["m1", "m2", "m3"].index(g)), e) for g, e in word])

def words_of_length(n):
    return ["".join(x) for x in product(ALPH, repeat=n)] if n else [""]

def quadratic_multipliers():
    return [(u, v) for i in range(3) for u in words_of_length(i)
            for v in words_of_length(2-i)]

def column(u, p, v):
    z = {}
    for k, c in p.items():
        if k and len(u) + len(k) + len(v) <= N:
            add(z, u + k + v, c)
    return z

def rotate_word(w):
    return "".join(str((int(x) + 1) % 3) for x in w)

def rotate_vector(v):
    return {rotate_word(k): c for k, c in v.items()}

def rank_exact(cols, degree=None):
    keys = sorted({k for col in cols for k in col
                   if degree is None or len(k) == degree})
    if not keys or not cols:
        return 0
    A = [[col.get(k, Q(0)) for col in cols] for k in keys]
    dm = DomainMatrix.from_list(
        [[SYMPY_QQ(int(x.numerator), int(x.denominator)) for x in row]
         for row in A], SYMPY_QQ)
    return int(dm.rank())

def sparse(v):
    return [{"word": k, "coefficient": str(c)}
            for k, c in sorted(v.items()) if c]

def main():
    prev = json.loads(PREV.read_text())
    assert prev["stage"] == 393
    assert prev["presentation_ranks"] == {
        "Wirtinger": 280, "candidate_inverses": 280, "combined": 314}
    words = parse_words()
    pairs = {}
    for i in range(1, 4):
        R = group_series(words[f"R{i}"])
        r = group_series(invword(words[f"r{i}"]))
        R.pop("", None)
        r.pop("", None)
        ds = []
        for u, v in quadratic_multipliers():
            a, b = column(u, R, v), column(u, r, v)
            d = {}
            for k, c in b.items():
                add(d, k, c)
            for k, c in a.items():
                add(d, k, -c)
            ds.append({"left": u, "right": v, "difference": d})
        pair_result = {
            "multiplier_count": len(ds),
            "degree_ranks": {str(d): rank_exact([x["difference"] for x in ds], d)
                             for d in range(3, 7)},
            "cumulative_ranks": {str(d): rank_exact(
                [{k: c for k, c in x["difference"].items() if len(k) <= d}
                 for x in ds]) for d in range(3, 7)},
            "representatives": [
                {"left": x["left"], "right": x["right"],
                 "degree_six_vector": sparse(
                     {k: c for k, c in x["difference"].items() if len(k) == 6})}
                for x in ds
            ]
        }
        pairs[f"R{i}_vs_r{i}^-1"] = pair_result

    # Test whether the cyclic permutation of meridian labels transports
    # the complete quadratic-multiplier discrepancy from pair i to i+1.
    symmetry = {}
    for i, j in ((1, 2), (2, 3), (3, 1)):
        pi = pairs[f"R{i}_vs_r{i}^-1"]["representatives"]
        pj = pairs[f"R{j}_vs_r{j}^-1"]["representatives"]
        matches = 0
        for a, b in zip(pi, pj):
            da = {t["word"]: Q(t["coefficient"]) for t in a["degree_six_vector"]}
            db = {t["word"]: Q(t["coefficient"]) for t in b["degree_six_vector"]}
            if rotate_vector(da) == db and rotate_word(a["left"]) == b["left"] and rotate_word(a["right"]) == b["right"]:
                matches += 1
        symmetry[f"{i}_to_{j}"] = {
            "exact_rotated_matches": matches, "total_multiplier_pairs": len(pi)}
    result = {
        "stage": 394,
        "method": "exact rational degree-sliced Magnus comparison of matched quadratic two-sided multipliers",
        "truncation": "homogeneous degrees 3 through 6",
        "comparison": "R_i versus r_i^-1, with all 27 monomial pairs (u,v) satisfying |u|+|v|=2",
        "pair_results": pairs,
        "cyclic_symmetry_test": {
            "permutation": "0->1, 1->2, 2->0",
            "matches_degree_six_vectors_and_multiplier_labels": symmetry
        },
        "interpretation": "The degree-wise ranks and explicit vectors locate the first homogeneous degree in which the matched quadratic-multiplier columns separate. The cyclic test is an exact test of the chosen marked-generator permutation, not a proof that the full marked group actions are conjugate.",
        "limitations": "All conclusions concern rational Magnus expansions truncated at degree six and the specified matched monomial multipliers. They do not decide equality of full two-sided ideals, equality of normal closures, or isomorphism of the groups."
    }
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()

# Trigger certificate persistence verification after workflow correction.

# Final rerun on current main head to persist the generated certificate.
