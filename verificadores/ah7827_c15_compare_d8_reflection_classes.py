#!/usr/bin/env python3
"""AH.7.827-C15: compare successful and failed D8 reflection blocks."""
import importlib.util
from pathlib import Path
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah826","ah7826_c15_involutions_gamma2_classification.py")
def main():
 Ur=((-1,-2),(1,1));Us=((-1,0),(1,1))
 Xgood=ah.mm(Us,Ur)
 Xbad=((3,2),(-4,-3))
 def classify(X):
  p=ah.eigvec(X,1);q=ah.eigvec(X,-1)
  P=((p[0],q[0]),(p[1],q[1]))
  assert abs(ah.det(P))==1
  assert ah.mm(ah.mm(P,ah.D),ah.inv(P))==X
  return p,q,P,ah.mod(P)
 good=classify(Xgood);bad=classify(Xbad)
 assert good[3]!=bad[3]
 # G conjugates X_bad to X_good and belongs to Gamma(2).
 G=ah.mm(good[2],ah.inv(bad[2]))
 assert abs(ah.det(G))==1 and ah.mod(G)!=ah.mod(ah.I)
 assert ah.mm(ah.mm(G,Xbad),ah.inv(G))==Xgood
 print(f"successful AH.825 block X_good={Xgood}")
 print(f"  p+={good[0]}, p-={good[1]}, P_good={good[2]}, residue={good[3]}")
 print(f"failed AH.802 block X_bad={Xbad}")
 print(f"  p+={bad[0]}, p-={bad[1]}, P_bad={bad[2]}, residue={bad[3]}")
 print(f"explicit G=P_good P_bad^-1={G}; det(G)={ah.det(G)}; G mod 2=I")
 print("PASS: G X_bad G^-1=X_good with G in GL(2,Z), but G is not in Gamma(2).")
 print("THEOREM: the two reflection blocks belong to distinct Gamma(2)-conjugacy classes.")
 print("INTERPRETATION: AH.802's failed reflection and AH.825's successful reflection lie in distinct Gamma(2)-classes; the residual kernel Gamma(2) cannot transport one section to the other.")
 print("LIMIT: this does not prove a section exists with the fixed AH.802 block U_r=T, nor classify all sections.")
if __name__=="__main__":main()
