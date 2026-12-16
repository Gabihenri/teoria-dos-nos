#!/usr/bin/env python3
"""Stage 583-CZ.3-S: signature-histogram inclusion-exclusion for weighted C8."""
from __future__ import annotations
import itertools, json, random, sys
P=5
NONZERO=(1,2,3,4)

def conv(a,b):
    out=[0]*P
    for x,n in enumerate(a):
        if n:
            for y,m in enumerate(b):
                if m: out[(x*y)%P]+=n*m
    return out

def add(dst,src,sign=1):
    for i,x in enumerate(src): dst[i]+=sign*x

def path_catalog(mat,c,r):
    """All 3-edge paths c -> row -> column -> r, keyed by internal (row,column)."""
    out={}
    for ri in range(len(mat)):
        if ri==r: continue
        a=mat[ri][c]
        if not a: continue
        for ci in range(len(mat[0])):
            if ci==c: continue
            b=mat[ri][ci]; d=mat[r][ci]
            if b and d:
                out[(ri,ci)]=(a*d*pow(b,3,P))%P
    return out

def hist(paths):
    h=[0]*P
    for s in paths.values(): h[s]+=1
    return h

def ie_hist(p,q):
    """Convolution inclusion-exclusion, after opposite-endpoint filtering."""
    hp,hq=hist(p),hist(q)
    out=conv(hp,hq)
    pr={}; qr={}; pc={}; qc={}
    for (r,c),s in p.items():
        pr.setdefault(r,[0]*P)[s]+=1
        pc.setdefault(c,[0]*P)[s]+=1
    for (r,c),s in q.items():
        qr.setdefault(r,[0]*P)[s]+=1
        qc.setdefault(c,[0]*P)[s]+=1
    for x in pr.keys() & qr.keys(): add(out,conv(pr[x],qr[x]),-1)
    for x in pc.keys() & qc.keys(): add(out,conv(pc[x],qc[x]),-1)
    for x in p.keys() & q.keys():
        z=[0]*P; z[p[x]]=1
        w=[0]*P; w[q[x]]=1
        add(out,conv(z,w))
    assert min(out)>=0
    return out

def direct_hist(p,q):
    out=[0]*P
    for (r,c),s in p.items():
        for (rr,cc),t in q.items():
            if r!=rr and c!=cc: out[(s*t)%P]+=1
    return out

def cycle_class_hist(mat):
    nr,nc=len(mat),len(mat[0])
    decompositions={1:0,2:0}
    for c1 in range(nc):
      for c2 in range(c1+1,nc):
       for r1 in range(nr):
        if not mat[r1][c2]: continue
        for r2 in range(nr):
         if r1==r2 or not mat[r2][c1]: continue
         p=path_catalog(mat,c1,r1)
         q=path_catalog(mat,c2,r2)
         # Opposite endpoints cannot be used as internal vertices.
         p={z:s for z,s in p.items() if z[0]!=r2 and z[1]!=c2}
         q={z:s for z,s in q.items() if z[0]!=r1 and z[1]!=c1}
         if not p or not q: continue
         got=ie_hist(p,q)
         assert got==direct_hist(p,q),(mat,c1,c2,r1,r2,got,direct_hist(p,q))
         cross=(mat[r1][c2]*mat[r2][c1])%P
         for t,n in enumerate(got):
          if n:
           h=(t*pow(cross,3,P))%P
           decompositions[1 if h in (1,4) else 2]+=n
    assert decompositions[1]%4==0 and decompositions[2]%4==0
    return {str(k):v//4 for k,v in decompositions.items()},sum(decompositions.values())//4

def run():
    n_support=0; n_cycles=0; classes={1:0,2:0}
    for mask in range(1<<16):
        mat=[[0]*4 for _ in range(4)]
        for r in range(4):
          for c in range(4):
            if mask&(1<<(4*r+c)):
              mat[r][c]=1+((mask*17+r*7+c*3)%4)
        result,total=cycle_class_hist(mat)
        n_support+=1; n_cycles+=total
        classes[1]+=result["1"]; classes[2]+=result["2"]
    rng=random.Random(5830319); random_total=0; random_classes={1:0,2:0}
    for _ in range(100):
        nc=rng.choice((5,6))
        mat=[[(rng.randrange(1,5) if rng.random()<.68 else 0) for _ in range(nc)] for _ in range(5)]
        result,total=cycle_class_hist(mat)
        random_total+=total; random_classes[1]+=result["1"]; random_classes[2]+=result["2"]
    return {
      "stage":"583-CZ.3-S-signature-histogram-inclusion-exclusion",
      "status":"passed","field":"F5",
      "exhaustive_K4_4_supports":n_support,
      "exhaustive_K4_4_cycles_by_inverse_class":{"{1,4}":classes[1],"{2,3}":classes[2]},
      "exhaustive_K4_4_cycles_total":n_cycles,
      "random_weighted_rectangular_matrices":100,
      "random_weighted_rectangular_cycles":random_total,
      "random_weighted_rectangular_cycles_by_inverse_class":{"{1,4}":random_classes[1],"{2,3}":random_classes[2]},
      "checks":[
        "signature histogram convolution over F5*",
        "inclusion-exclusion subtracting shared internal rows and columns and adding exact shared (row,column) pairs",
        "opposite endpoint exclusions before histogram construction",
        "histogram counts agree bin-by-bin with direct path-pair enumeration for every tested join",
        "each unoriented C8 class count is divisible by four decompositions"
      ],
      "scope":"Exhaustive K4,4 supports with nonzero F5 labels and 100 random weighted rectangular matrices. This validates the component-level counting identity only; no global full-matrix holonomy census is claimed."
    }

def main():
    if len(sys.argv)!=2: raise SystemExit("usage: verify_stage583cz3s_f5_c8_histogram_ie.py OUTPUT.json")
    result=run()
    with open(sys.argv[1],"w",encoding="utf-8") as f: json.dump(result,f,sort_keys=True,indent=2);f.write("\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__": main()
