#!/usr/bin/env python3
"""AH.7.828-C15: audit whether the AH.825 section transports by Gamma(2)."""
import importlib.util
from pathlib import Path
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah826","ah7826_c15_involutions_gamma2_classification.py")
Ur=((-1,-2),(1,1));Us=((-1,0),(1,1))
Xgood=ah.mm(Us,Ur) # D8 relation gives (U_s U_r)^2=I.
Xbad=((3,2),(-4,-3))
def classify(X):
 p=ah.eigvec(X,1);q=ah.eigvec(X,-1)
 P=((p[0],q[0]),(p[1],q[1]))
 assert abs(ah.det(P))==1
 assert ah.mm(ah.mm(P,ah.D),ah.inv(P))==X
 return p,q,P,ah.mod(P)
def main():
 good=classify(Xgood);bad=classify(Xbad)
 assert Xgood!=Xbad and good[3]!=bad[3]
 G=ah.mm(good[2],ah.inv(bad[2]))
 assert abs(ah.det(G))==1
 assert ah.mm(ah.mm(G,Xbad),ah.inv(G))==Xgood
 assert ah.mod(G)!=ah.mod(ah.I)
 print(f"AH.825 successful reflection X_good=U_s U_r={Xgood}")
 print(f"  P_good={good[2]}, residue={good[3]}")
 print(f"AH.802 failed reflection X_bad={Xbad}")
 print(f"  P_bad={bad[2]}, residue={bad[3]}")
 print(f"GL(2,Z) conjugator G=P_good P_bad^-1={G}; det(G)={ah.det(G)}; mod2={ah.mod(G)}")
 print("PASS: G conjugates X_bad to X_good but G is not in Gamma(2).")
 print("THEOREM: the two reflections are in distinct Gamma(2)-conjugacy classes.")
 print("CONCLUSION: the residual kernel C0=Gamma(2) cannot transport the AH.825 section to the AH.802 reflection.")
 print("LIMIT: this does not rule out transport by automorphisms outside C0 or a separate section with U_r=T.")
if __name__=="__main__":main()
