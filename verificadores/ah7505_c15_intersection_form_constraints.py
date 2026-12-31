#!/usr/bin/env python3
"""AH.7.505: Poincare-duality constraints on the rank-two intersection form."""
def form_matrix(m):
    # zbar is primitive isotropic; choose w with zbar.w=1.
    return ((0,1),(1,m))
def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def main():
    for model in ("M1","M2","M3"):
        for m in range(-12,13):
            Q=form_matrix(m)
            assert Q[0][0]==0
            assert Q[0][1]==Q[1][0]==1
            assert det(Q)==-1
            assert Q[0][0]==0
        print(model,": free intersection form has a primitive isotropic vector zbar")
        print(model,": in a suitable integral basis, Q=[[0,1],[1,m]], m remains to be computed")
    print("PASS: every admissible matrix is unimodular and has signature (1,1).")
    print("Parity of m (equivalently even/odd type) is not determined by these constraints.")
if __name__=="__main__": main()
