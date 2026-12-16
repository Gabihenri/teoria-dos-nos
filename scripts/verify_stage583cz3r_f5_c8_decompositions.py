#!/usr/bin/env python3
"""Stage 583-CZ.3-R: verify C8 holonomy from all four 3-path decompositions."""
from __future__ import annotations
import itertools, json, random, sys
P=5

def inv(x): return pow(x,3,P)

def candidates(nr,nc):
    out=[]
    for rows in itertools.combinations(range(nr),4):
        for cols in itertools.combinations(range(nc),4):
            c0=cols[0]
            for tail in itertools.permutations(cols[1:]):
                cs=(c0,)+tail
                for rs in itertools.permutations(rows):
                    es=tuple(edge for i in range(4) for edge in (
                        (rs[i],cs[i]),(rs[i],cs[(i+1)%4])))
                    out.append(es)
    # Every undirected C8 occurs four times in this parameterization.
    unique={frozenset(e):e for e in out}
    return list(unique.values())

def h_direct(mat,es):
    w=[mat[r][c] for r,c in es]
    n=d=1
    for i,x in enumerate(w):
        if i%2==0:n=n*x%P
        else:d=d*x%P
    return n*inv(d)%P

def h_from_decomposition(mat,es,k):
    # The two omitted opposite edges are the cross edges. The remaining
    # two 3-edge paths have a row and a column endpoint each.
    w=lambda i:mat[es[i%8][0]][es[i%8][1]]
    p1=[w(k+1),w(k+2),w(k+3)]
    p2=[w(k+5),w(k+6),w(k+7)]
    s1=p1[0]*p1[2]*inv(p1[1])%P
    s2=p2[0]*p2[2]*inv(p2[1])%P
    cross=w(k)*w(k+4)%P
    product=s1*s2%P
    if k%2==1:
        return product*inv(cross)%P
    return cross*inv(product)%P

def cls(h): return 1 if h in (1,4) else 2

def check(mat,es):
    h=h_direct(mat,es)
    got=[]
    for k in range(4):
        q=h_from_decomposition(mat,es,k)
        assert q==h,(es,k,h,q)
        got.append(q)
    assert len({cls(x) for x in got})==1
    return cls(h)

def rescale(mat,rs,cs):
    return [[mat[r][c]*rs[r]*cs[c]%P for c in range(len(mat[0]))]
            for r in range(len(mat))]

def run_matrix(mat,cat):
    counts={1:0,2:0}; cycles=0
    for es in cat:
        if all(mat[r][c] for r,c in es):
            z=check(mat,es);counts[z]+=1;cycles+=1
    return cycles,counts

def main():
    if len(sys.argv)!=2:raise SystemExit("usage: verify_stage583cz3r_f5_c8_decompositions.py OUTPUT.json")
    cat44=candidates(4,4)
    assert len(cat44)==72
    supports=cycles=decompositions=0; totals={1:0,2:0}
    for mask in range(1<<16):
        mat=[[0]*4 for _ in range(4)]
        for r in range(4):
            for c in range(4):
                if mask&(1<<(4*r+c)):
                    mat[r][c]=1+((mask*17+r*7+c*3)%4)
        n,counts=run_matrix(mat,cat44)
        supports+=1;cycles+=n;decompositions+=4*n
        totals[1]+=counts[1];totals[2]+=counts[2]
        if n:
            rs=[1+(mask+2*r)%4 for r in range(4)]
            cs=[1+(mask+3*c+1)%4 for c in range(4)]
            scaled=rescale(mat,rs,cs)
            for es in cat44:
                if all(mat[r][c] for r,c in es):
                    assert cls(h_direct(mat,es))==cls(h_direct(scaled,es))
    rng=random.Random(5830318);random_matrices=100;random_cycles=0;random_decomp=0
    random_totals={1:0,2:0}
    cats={(5,5):candidates(5,5),(5,6):candidates(5,6)}
    for _ in range(random_matrices):
        nc=rng.choice((5,6))
        mat=[[(rng.randrange(1,5) if rng.random()<.68 else 0) for _ in range(nc)] for _ in range(5)]
        n,counts=run_matrix(mat,cats[(5,nc)])
        random_cycles+=n;random_decomp+=4*n
        random_totals[1]+=counts[1];random_totals[2]+=counts[2]
    result={
      "stage":"583-CZ.3-R-F5-C8-four-decomposition-verification",
      "status":"passed","field":"F5",
      "exhaustive_K4_4_supports":supports,"exhaustive_K4_4_cycles":cycles,
      "exhaustive_K4_4_decompositions_checked":decompositions,
      "exhaustive_K4_4_holonomy_classes":{"{1,4}":totals[1],"{2,3}":totals[2]},
      "random_weighted_rectangular_matrices":random_matrices,
      "random_weighted_rectangular_cycles":random_cycles,
      "random_weighted_rectangular_decompositions_checked":random_decomp,
      "random_weighted_rectangular_holonomy_classes":{"{1,4}":random_totals[1],"{2,3}":random_totals[2]},
      "checks":[
        "for every tested C8, each of its four 3-path decompositions reproduces the same oriented holonomy",
        "formula uses path signature s=(first_edge*third_edge)/middle_edge in F5*",
        "unoriented inverse class is unchanged by diagonal row/column rescaling"
      ],
      "scope":"Exhaustive support graphs K4,4 with deterministic nonzero F5 labels and random weighted rectangular matrices; this is a decomposition-level validation only, not a full-source-matrix census or topological invariant."
    }
    with open(sys.argv[1],"w",encoding="utf-8") as f:
        json.dump(result,f,sort_keys=True,indent=2);f.write("\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
