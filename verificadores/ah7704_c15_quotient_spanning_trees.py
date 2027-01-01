#!/usr/bin/env python3
"""AH.7.704-C15: exact spanning-tree count of the AH.702 quotient."""
from fractions import Fraction

V = ["C0", "C1", "C2", "S0", "S1", "S2"]
E = [
    ("C0", "S0"), ("C0", "S1"), ("C0", "S2"),
    ("C1", "S1"), ("C1", "S2"),
    ("C2", "S0"), ("C2", "S2"),
]
n = len(V)
idx = {v:i for i,v in enumerate(V)}
L = [[0]*n for _ in V]
for u,v in E:
    i,j=idx[u],idx[v]
    L[i][i]+=1; L[j][j]+=1
    L[i][j]-=1; L[j][i]-=1

def determinant_bareiss(a):
    a=[row[:] for row in a]
    n=len(a)
    sign=1
    prev=1
    for k in range(n-1):
        if a[k][k] == 0:
            swap=next((i for i in range(k+1,n) if a[i][k]),None)
            if swap is None:
                return 0
            a[k],a[swap]=a[swap],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=a[i][j]*pivot-a[i][k]*a[k][j]
                assert num % prev == 0
                a[i][j]=num//prev
        for i in range(k+1,n):
            a[i][k]=0
        prev=pivot
    return sign*a[-1][-1]

cofactor=[row[:-1] for row in L[:-1]]
count=determinant_bareiss(cofactor)
print("quotient_vertices", n)
print("quotient_edges", len(E))
print("laplacian_diagonal", [L[i][i] for i in range(n)])
print("spanning_tree_count", count)
assert n == 6 and len(E) == 7
assert count > 0
print("AH.704 PASS: exact Matrix-Tree cofactor computed with fraction-free Bareiss elimination.")
print("Scope: spanning trees of the finite quotient graph only; no topological conclusion.")
