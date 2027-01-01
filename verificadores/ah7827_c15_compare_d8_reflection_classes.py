#!/usr/bin/env python3
"""AH.7.827-C15: locate the successful and failed D8 reflection blocks."""
import importlib.util
from pathlib import Path
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah826","ah7826_c15_involutions_gamma2_classification.py")
def mm(A,B):return ah.mm(A,B)
def classify(X):
 p=ah.eigvec(X,1);q=ah.eigvec(X,-1)
 P=((p[0],q[0]),(p[1],q[1]))
 assert abs(ah.det(P))==1
 assert mm(mm(P,ah.D),ah.inv(P))==X
 return p,q,P,ah.mod(P)
def main():
 Ur=((-1,-2),(1,1));Us=((-1,0),(1,1))
 Xgood=mm(Us,ah.inv(Ur))
 Xbad=((3,2),(-4,-3))
 good=classify(Xgood);bad=classify(Xbad)
 assert good[3]!=bad[3]
 assert ah.mod(Xgood)==ah.mod(Xbad)==ah.mod(ah.I)
 print(f"successful AH.825 block X_good={Xgood}")
 print(f"  primitive eigenvectors p+={good[0]}, p-={good[1]}; P={good[2]}; residue={good[3]}")
 print(f"failed AH.802 block X_bad={Xbad}")
 print(f"  primitive eigenvectors p+={bad[0]}, p-={bad[1]}; P={bad[2]}; residue={bad[3]}")
 print("PASS: both are noncentral involutions in Gamma(2), but their GL(2,F2) labels differ.")
 print("THEOREM: they are not conjugate by Gamma(2); the AH.802 failure cannot be transported to the AH.825 witness by the residual kernel C0=Gamma(2).")
 print("LIMIT: this distinguishes two reflection classes only; the other four classes and their D8 twist fibers remain to be tested.")
if __name__=="__main__":main()
