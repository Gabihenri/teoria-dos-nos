#!/usr/bin/env python3
"""AH.7.550-C15: integral equivalence diagnostics for the three involution models."""
from itertools import product
from pathlib import Path
import importlib.util
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

spec=importlib.util.spec_from_file_location("base","verificadores/ah7529_c15_class2_central_lift_constraints.py")
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
def matrix(x):return sp.Matrix(x)
def invariants(name,d):
    H=matrix(d["H"]);a=sp.Matrix(d["a"])
    char=sp.factor(H.charpoly().as_expr())
    snf_plus=smith_normal_form(H-sp.eye(4),domain=ZZ)
    snf_minus=smith_normal_form(H+sp.eye(4),domain=ZZ)
    def diag(M):return tuple(abs(int(M[i,i])) for i in range(4))
    return H,a,char,diag(snf_plus),diag(snf_minus)
def intertwiner_space(H1,H2,a1,a2):
    # Unknown P is row-major 4x4. Equations P H1 = H2 P and P a1=a2.
    vars=sp.symbols("p0:16")
    P=sp.Matrix(4,4,vars)
    equations=list(P*H1-H2*P)+list(P*a1-a2)
    A,b=sp.linear_eq_to_matrix(equations,vars)
    ns=A.nullspace()
    affine=sp.linsolve((A,b),vars)
    if affine is sp.EmptySet:
        return [], None
    return [sp.Matrix(4,4,v) for v in ns], next(iter(affine))
def main():
    data={name:invariants(name,d) for name,d in base.MODELS.items()}
    for name,(H,a,char,splus,sminus) in data.items():
        print(name,"charpoly =",char)
        print(name,"SNF(H-I) diagonal =",splus)
        print(name,"SNF(H+I) diagonal =",sminus)
        print(name,"a =",tuple(a))
    names=list(data)
    for i in range(len(names)):
      for j in range(i+1,len(names)):
        n1,n2=names[i],names[j]
        H1,a1,*_=data[n1];H2,a2,*_=data[n2]
        same_inv=(data[n1][2:]==data[n2][2:])
        print(n1,n2,"characteristic/SNF invariants equal =",same_inv)
        ns,particular=intertwiner_space(H1,H2,a1,a2)
        print(n1,n2,"dimension of homogeneous rational intertwiner space fixing a =",len(ns))
        found=None
        # Enumerate affine free parameters around the particular solution; positive result is a witness.
        if particular is not None and len(ns)<=4:
          free=sorted(set().union(*(x.free_symbols for x in particular)))
          if len(free)<=4:
            for coeffs in product(range(-2,3),repeat=len(free)):
              vals=dict(zip(free,coeffs))
              P=sp.Matrix(4,4,[sp.simplify(x.subs(vals)) for x in particular])
              det=P.det()
              if det in (1,-1) and P*H1==H2*P and P*a1==a2:
                found=(P,det);break
        if found:
          print(n1,n2,"UNIMODULAR INTERTWINER FOUND, det =",found[1])
          print(found[0])
        else:
          print(n1,n2,"no bounded unimodular witness found; this is NOT a proof of non-isomorphism")
    print("PASS: exact characteristic-polynomial, Smith-form and rational-intertwiner diagnostics completed.")
    print("Scope: tests conjugacies carrying the distinguished vector a to a'. A negative bounded search is inconclusive.")
if __name__=="__main__":main()
