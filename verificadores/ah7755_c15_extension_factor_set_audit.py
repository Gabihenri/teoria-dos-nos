#!/usr/bin/env python3
"""AH.7.755-C15 — finite quotient and factor-set consistency audit."""
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location(
    "ah751",Path(__file__).with_name("ah7751_c15_liftable_pairing_isometries.py"))
ah=importlib.util.module_from_spec(spec); spec.loader.exec_module(ah)

def mm(A,B):
    return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2
                       for j in range(len(B[0]))) for i in range(len(A)))
def ident(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def main():
    assert len(ah.ISO)==24
    for name in ah.MODELS:
        for k in range(1,9):
            G=ah.liftable(name,k)
            expected=8 if name in ("M2","M3") and k==1 else 24
            assert len(G)==expected
            pairs=set(G)
            for A,B in G:
                assert A in ah.GL3 and B in ah.GL2
                assert all(ah.beta(ah.mv(A,u),ah.mv(A,v))==
                           ah.mv(B,ah.beta(u,v))
                           for u in ah.VEC for v in ah.VEC)
            for A,B in G:
                for C,D in G:
                    AC,BD=mm(A,C),mm(B,D)
                    assert (AC,BD) in pairs
            assert (ident(3),ident(2)) in pairs
            # The finite quotient is a group, but its lift to Aut(N)
            # requires a section satisfying all relations, not merely
            # individual preservation of q.
            print(f"{name}, k={k}: |G|={len(G)}; closed under composition; "
                  "section/cocycle not decided")
    print("PASS: exact finite quotient group audit.")
    print("No splitting conclusion is drawn: a set of individual lifts")
    print("does not establish a homomorphic section.")
if __name__=="__main__": main()
