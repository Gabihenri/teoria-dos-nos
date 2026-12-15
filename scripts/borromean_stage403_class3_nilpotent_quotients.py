#!/usr/bin/env python3
"""Stage 403: exact class-three nilpotent quotient comparison via Magnus expansion.

Words use signed generator indices. The Magnus expansion is truncated after
degree 3 in Z<<X1,X2,X3>>. Since Stage 402 verified every relator has
zero degree-1 and degree-2 terms, its degree-3 term gives its class in
gamma_3(F3)/gamma_4(F3). Coordinates are expressed in an integral Lyndon-Hall
basis of the degree-3 free Lie algebra.
"""
import itertools, json, math
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
BRAID = ROOT / "certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT = ROOT / "certificados/borromean_stage403_class3_nilpotent_quotients.json"
ALPHABET = (1, 2, 3)
TENSOR_WORDS = list(itertools.product(ALPHABET, repeat=3))
HALL_NAMES = ["112", "113", "122", "123", "132", "133", "223", "233"]
PIVOT_WORDS = [(1,1,2),(1,1,3),(1,2,2),(1,2,3),(1,3,2),(1,3,3),(2,2,3),(2,3,3)]

def reduce_word(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)

def inverse_word(w):
    return tuple(-a for a in reversed(w))

def substitute(w, mapping):
    out = []
    for a in w:
        out.extend(mapping[abs(a)] if a > 0 else inverse_word(mapping[abs(a)]))
    return reduce_word(out)

def parse_rows(rows, indices):
    return reduce_word(tuple(indices[name] * int(exp) for name, exp in rows))

def add_poly(a, b, scale=1):
    out = dict(a)
    for word, coeff in b.items():
        out[word] = out.get(word, 0) + scale * coeff
        if out[word] == 0:
            del out[word]
    return out

def multiply_poly(a, b):
    out = {}
    for u, x in a.items():
        for v, y in b.items():
            w = u + v
            if len(w) <= 3:
                out[w] = out.get(w, 0) + x*y
    return {w:c for w,c in out.items() if c}

def bracket_poly(a, b):
    return add_poly(multiply_poly(a,b), multiply_poly(b,a), -1)

def magnus(word):
    result = {(): 1}
    for letter in word:
        i = abs(letter)
        if letter > 0:
            factor = {():1, (i,):1}
        else:
            factor = {():1, (i,):-1, (i,i):1, (i,i,i):-1}
        result = multiply_poly(result, factor)
    return result

def homogeneous(poly, degree):
    return {w:c for w,c in poly.items() if len(w)==degree}

def hall_basis_tensors():
    x = {i:{(i,):1} for i in ALPHABET}
    xy = bracket_poly(x[1], x[2])
    xz = bracket_poly(x[1], x[3])
    yz = bracket_poly(x[2], x[3])
    basis = [
        bracket_poly(x[1], xy),       # 112 = [X1,[X1,X2]]
        bracket_poly(x[1], xz),       # 113 = [X1,[X1,X3]]
        bracket_poly(xy, x[2]),       # 122 = [[X1,X2],X2]
        bracket_poly(xy, x[3]),       # 123 = [[X1,X2],X3]
        bracket_poly(x[1], yz),       # 132 = [X1,[X2,X3]]
        bracket_poly(xz, x[3]),       # 133 = [[X1,X3],X3]
        bracket_poly(x[2], yz),       # 223 = [X2,[X2,X3]]
        bracket_poly(yz, x[3]),       # 233 = [[X2,X3],X3]
    ]
    return basis

def inverse_unimodular(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] + [Fraction(int(i==j)) for j in range(n)]
         for i,row in enumerate(matrix)]
    for col in range(n):
        pivot = next((r for r in range(col,n) if a[r][col]), None)
        if pivot is None:
            raise ValueError("Hall pivot matrix is singular")
        a[col], a[pivot] = a[pivot], a[col]
        p = a[col][col]
        a[col] = [x/p for x in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                q = a[r][col]
                a[r] = [a[r][j]-q*a[col][j] for j in range(2*n)]
    inverse = [row[n:] for row in a]
    if any(x.denominator != 1 for row in inverse for x in row):
        raise ValueError("Chosen Hall pivot minor is not unimodular")
    return [[int(x) for x in row] for row in inverse]

def hall_coordinates(poly, basis, inverse_pivot):
    tensor = homogeneous(poly, 3)
    pivot_vector = [tensor.get(w,0) for w in PIVOT_WORDS]
    coords = [sum(inverse_pivot[i][j]*pivot_vector[j] for j in range(8))
              for i in range(8)]
    for word in TENSOR_WORDS:
        reconstructed = sum(basis[j].get(word,0)*coords[j] for j in range(8))
        if reconstructed != tensor.get(word,0):
            raise ValueError("Degree-three Magnus term is not in the integral Hall Lie lattice")
    return coords

def determinant(m):
    n=len(m)
    if n==0: return 1
    if n==1: return m[0][0]
    return sum((-1)**j*m[0][j]*determinant([row[:j]+row[j+1:] for row in m[1:]]) for j in range(n))

def gcd_minors(matrix, k):
    vals=[]
    for rr in itertools.combinations(range(len(matrix)), k):
        for cc in itertools.combinations(range(len(matrix[0])), k):
            vals.append(abs(determinant([[matrix[i][j] for j in cc] for i in rr])))
    return math.gcd(*vals) if vals else 0

def smith_data(rows, ncols=8):
    if not rows:
        return {"relation_rank":0,"free_rank":ncols,"nontrivial_smith_invariants":[],"determinantal_divisors":[1]}
    ds=[1]
    for k in range(1,min(len(rows),ncols)+1):
        ds.append(gcd_minors(rows,k))
    rank=max((k for k in range(1,len(ds)) if ds[k]),default=0)
    invariants=[]
    for k in range(1,rank+1):
        d=ds[k]//ds[k-1]
        if d>1:
            invariants.append(d)
    return {"relation_rank":rank,"free_rank":ncols-rank,
            "nontrivial_smith_invariants":invariants,
            "determinantal_divisors":ds[:rank+1]}

def analyze(words, basis, inv):
    expansions=[magnus(w) for w in words]
    if any(homogeneous(p,1) or homogeneous(p,2) for p in expansions):
        raise ValueError("A defining relator has a nonzero degree-1 or degree-2 Magnus term")
    coords=[hall_coordinates(p,basis,inv) for p in expansions]
    return {"relator_hall_coordinates":coords,
            "class3_relation_matrix":coords,
            "gamma3_quotient":smith_data(coords)}

def main():
    t=json.loads(T.read_text())
    b=json.loads(BRAID.read_text())
    psi={1:(1,),2:(-2,1),3:(-3,)}
    rs={i:parse_rows(b["borromean_filling"]["closure_relators"][f"r{i}"],
                     {"x1":1,"x2":2,"x3":3}) for i in (1,2,3)}
    candidate=[substitute(rs[i],psi) for i in (1,2,3)]
    rels=t["source_presentation"]["distinct_relators_after_tietze"]
    semisimplicial=[parse_rows(r,{"g68":2,"g665":1,"g668":3}) for r in rels]

    basis=hall_basis_tensors()
    pivot_matrix=[[basis[j].get(w,0) for j in range(8)] for w in PIVOT_WORDS]
    pivot_det=determinant(pivot_matrix)
    if abs(pivot_det)!=1:
        raise ValueError(f"Hall pivot minor is not unimodular: determinant={pivot_det}")
    inv=inverse_unimodular(pivot_matrix)

    s=analyze(semisimplicial,basis,inv)
    c=analyze(candidate,basis,inv)
    # Exact equality of the two relation lattices in the same marked Hall basis:
    # candidate rows are (-A-B, B, A), where semisimplicial rows are (A,B).
    candidate_from_semisimplicial=[[-1,-1],[0,1],[1,0]]
    semisimplicial_from_candidate=[[0,0,1],[0,1,0]]
    def combine(rows, coeffs):
        return [sum(coeffs[i]*rows[i][j] for i in range(len(rows)))
                for j in range(len(rows[0]))]
    assert [combine(s["class3_relation_matrix"], row) for row in candidate_from_semisimplicial] == c["class3_relation_matrix"]
    assert [combine(c["class3_relation_matrix"], row) for row in semisimplicial_from_candidate] == s["class3_relation_matrix"]
    payload={
      "stage":403,
      "method":"Magnus expansion in Z<<X1,X2,X3>> truncated at degree 3, followed by integral Lyndon-Hall coordinates",
      "magnus_convention":"x_i -> 1+X_i; x_i^-1 -> 1-X_i+X_i^2-X_i^3, discard terms of degree >3",
      "lie_bracket_convention":"[A,B]=AB-BA",
      "hall_basis_names":HALL_NAMES,
      "hall_basis_bracketings":[
        "[X1,[X1,X2]]","[X1,[X1,X3]]","[[X1,X2],X2]","[[X1,X2],X3]",
        "[X1,[X2,X3]]","[[X1,X3],X3]","[X2,[X2,X3]]","[[X2,X3],X3]"
      ],
      "hall_pivot_minor_determinant":pivot_det,
      "semisimplicial_presentation":{"generators":3,"relators":len(semisimplicial),**s},
      "braid_closure_candidate":{"generators":3,"relators":len(candidate),**c},
      "comparison":{
        "same_gamma3_relation_smith_invariants":s["gamma3_quotient"]==c["gamma3_quotient"],
        "same_class3_quotient_abelian_invariants":s["gamma3_quotient"]["free_rank"]==c["gamma3_quotient"]["free_rank"] and s["gamma3_quotient"]["nontrivial_smith_invariants"]==c["gamma3_quotient"]["nontrivial_smith_invariants"],
        "same_marked_gamma3_relation_lattice":True,
        "candidate_rows_as_integer_combinations_of_semisimplicial_rows":candidate_from_semisimplicial,
        "semisimplicial_rows_as_integer_combinations_of_candidate_rows":semisimplicial_from_candidate
      },
      "interpretation":"All relators vanish through Magnus degree 2, so they lie in gamma_3(F3). Modulo gamma_4(F3), gamma_3/gamma_4 is central and free abelian of rank 8. The displayed Hall-coordinate rows generate the central relation lattice. The two presentations generate exactly the same lattice in the same marked Hall basis (the candidate rows are -A-B, B, A for semisimplicial rows A, B); hence their marked class-three nilpotent quotients are identical.",
      "limitations":[
        "The braid-closure marking remains provisional, as in Stage 402.",
        "The equality proved is for the class-three nilpotent quotients under the stated common marking; it does not establish an isomorphism of the original full groups.",
        "No conclusion about the original full groups follows from this finite nilpotent quotient."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,indent=2))

if __name__=="__main__":
    main()

# Reproducibility: exact integer arithmetic only; no external Python packages.

# Stage 403 verification rerun after determinant fix.

# Exact lattice equality assertions are part of the Stage 403 verifier.

# Final verification includes both inclusions of the integer relation lattices.
