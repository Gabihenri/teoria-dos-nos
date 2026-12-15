#!/usr/bin/env python3
"""Stage 395: C3 transport of the degree-six discrepancy spaces."""
import json
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ

ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C = ROOT / "certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV = ROOT / "certificados/borromean_stage394_origin_degree6_separations.json"
OUT = ROOT / "certificados/borromean_stage395_c3_discrepancy_transport.json"
N = 6
LETTERS = "012"

def add(d,k,v):
    d[k]=d.get(k,Q(0))+v
    if not d[k]: del d[k]

def mul(a,b):
    z={}
    for x,c in a.items():
        for y,e in b.items():
            if len(x)+len(y)<=N: add(z,x+y,c*e)
    return z

def expword(word):
    p={"":Q(1)}
    for g,e in word:
        f={"":Q(1)}
        for n in range(1,N+1): f[g*n]=Q(e**n,factorial(n))
        p=mul(p,f)
    return p

def invword(w): return [(g,-e) for g,e in reversed(w)]
def series(w): return expword([(str(["m1","m2","m3"].index(g.replace("x","m"))),e) for g,e in w])
def words(n): return ["".join(x) for x in product(LETTERS,repeat=n)] if n else [""]
def multipliers(): return [(u,v) for k in range(3) for u in words(k) for v in words(2-k)]

def column(u,p,v):
    z={}
    for k,c in p.items():
        if k and len(u)+len(k)+len(v)<=N: add(z,u+k+v,c)
    return z

def degree6(v): return {k:c for k,c in v.items() if len(k)==6}
def sigma_word(w): return "".join(str((int(c)+1)%3) for c in w)
def sigma_vec(v): return {sigma_word(k):c for k,c in v.items()}

def rank(cols):
    keys=sorted({k for col in cols for k in col})
    if not keys or not cols: return 0
    mat=[[col.get(k,Q(0)) for col in cols] for k in keys]
    dm=DomainMatrix.from_list([[QQ(int(x.numerator),int(x.denominator)) for x in row] for row in mat],QQ)
    return int(dm.rank())

def sparse(v):
    return [{"word":k,"coefficient":str(c)} for k,c in sorted(v.items()) if c]

def main():
    prev=json.loads(PREV.read_text())
    assert prev["stage"]==394
    w=json.loads(W.read_text())
    c=json.loads(C.read_text())
    relW=w["target_presentation"]["relators"]
    relC=c["borromean_filling"]["closure_relators"]
    pairs={}
    for i in range(1,4):
        R=series(relW[f"R{i}"]); r=series(invword(relC[f"r{i}"]))
        R.pop("",None); r.pop("",None)
        ds=[]
        for u,v in multipliers():
            a=column(u,R,v); b=column(u,r,v); d={}
            for k,x in b.items(): add(d,k,x)
            for k,x in a.items(): add(d,k,-x)
            ds.append(degree6(d))
        pairs[i]=ds

    transports={}
    for i,j in ((1,2),(2,3),(3,1)):
        src=[sigma_vec(v) for v in pairs[i]]
        tgt=pairs[j]
        rsrc=rank(src); rtgt=rank(tgt); runion=rank(src+tgt)
        inter=rsrc+rtgt-runion
        # Apply sigma to the actual multiplier labels as a separate bookkeeping check.
        labels=[(sigma_word(u),sigma_word(v)) for u,v in multipliers()]
        exact=0
        target_lookup={(u,v):k for k,(u,v) in enumerate(multipliers())}
        for idx,(u,v) in enumerate(labels):
            if (u,v) in target_lookup and src[idx]==tgt[target_lookup[(u,v)]]:
                exact+=1
        transports[f"{i}_to_{j}"]={
            "source_rank":rsrc,"target_rank":rtgt,"union_rank":runion,
            "intersection_dimension":inter,"same_degree_six_subspace":inter==rsrc==rtgt,
            "exact_transported_basis_columns":exact,"total_columns":27,
            "source_transported_vectors":[sparse(x) for x in src]
        }

    allcols=[v for i in range(1,4) for v in pairs[i]]
    global_rank=rank(allcols)
    result={
      "stage":395,
      "action":"sigma(m1)=m2, sigma(m2)=m3, sigma(m3)=m1",
      "scope":"degree-six homogeneous discrepancy spaces from Stage 394, rational coefficients",
      "transport_comparisons":transports,
      "joint_three_pair_rank":global_rank,
      "joint_three_pair_column_count":81,
      "interpretation":"Subspace transport is tested by exact rational ranks: the intersection dimension is rank(source)+rank(target)-rank(union). Equality of degree-six subspaces is distinct from equality of individually indexed basis vectors.",
      "limitations":"This is a comparison in the degree-six homogeneous tensor space under the free-generator permutation. It does not incorporate conjugating words for relator images, does not pass to the quotient by the Borromean relators, and does not establish conjugacy of outer automorphisms or peripheral equivalence."
    }
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="transport_comparisons"},indent=2))
    print(json.dumps({k:{kk:vv for kk,vv in v.items() if kk!="source_transported_vectors"} for k,v in transports.items()},indent=2))

if __name__=="__main__": main()
