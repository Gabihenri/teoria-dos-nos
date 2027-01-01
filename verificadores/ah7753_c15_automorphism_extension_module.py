#!/usr/bin/env python3
"""AH.7.753-C15 — central twist module for the automorphism extension."""
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location(
    "ah7751", Path(__file__).with_name("ah7751_c15_liftable_pairing_isometries.py"))
ah=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ah)

def mul(A,B):
    return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2
                       for j in range(len(B[0]))) for i in range(len(A)))
def encode(M):
    return sum((M[i][j]&1)<<(3*i+j) for i in range(2) for j in range(3))
def decode(n):
    return tuple(tuple((n>>(3*i+j))&1 for j in range(3)) for i in range(2))
def act(pair,phi):
    A,B=pair
    return encode(mul(mul(B,decode(phi)),ah.inv(A)))

def audit(G):
    maps=set(range(64))
    assert {act(g,p) for g in G for p in maps}==maps
    byA={A:B for A,B in G}
    for A,B in G:
        for C,D in G:
            assert byA[mul(A,C)]==mul(B,D)
    unseen=set(maps); sizes=[]
    while unseen:
        p=min(unseen)
        orbit={act(g,p) for g in G}
        assert p in orbit
        sizes.append(len(orbit)); unseen-=orbit
    counts=sorted((s,sizes.count(s)) for s in set(sizes))
    fixed=sum(1 for p in maps if all(act(g,p)==p for g in G))
    return counts,fixed

def main():
    assert len(ah.ISO)==24
    for name in ah.MODELS:
        for k in range(1,9):
            G=ah.liftable(name,k)
            target=8 if name in ("M2","M3") and k==1 else 24
            assert len(G)==target
            counts,fixed=audit(G)
            print(f"{name}, k={k}: |G|={target}; orbit sizes/counts={counts}; fixed={fixed}")
    print("PASS: the 64 central twists form Hom(V,T) ~= C2^6.")
    print("Conjugation action: (A,B).phi = B phi A^{-1}; group law verified.")
    print("This certifies the module action, not splitting of the full Aut extension.")
    print("Scope: canonical B_0 normalizers in encoded models M1-M3.")
if __name__=="__main__":
    main()
