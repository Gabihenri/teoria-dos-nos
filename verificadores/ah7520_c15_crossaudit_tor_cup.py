#!/usr/bin/env python3
"""AH.7.520: cross-audit two independent normalized-bar constructions of Tor cycles."""
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("ah7501",Path("verificadores/ah7501_c15_tor_bar_cup.py"))
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
CHARS={
 "M1":((0,0,0,0,1),(0,1,0,1,0),(1,0,0,0,0),(0,1,0,0,0)),
 "M2":((1,0,0,0,0),(0,0,0,0,1),(0,0,0,1,0)),
 "M3":((1,0,0,1,0),(1,0,0,1,1),(0,0,0,1,0)),
}
# AH.516 frozen matrices, row-major in the same AH.514 character order.
EXPECTED={
 "M1":((0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0),
       (0,1,0,1,1,0,0,1,0,0,0,0,1,1,0,1)),
 "M2":((0,0,0,0,0,1,0,1,1),),
 "M3":((0,0,1,0,0,0,1,0,1),),
}
def char(c,g):
 return (old.dot(c[:4],g[0])+c[4]*g[1])%2
def evaluate(chain,alpha,beta):
 return sum(coef*char(alpha,g)*char(beta,h) for coef,(g,h) in chain)%2
def main():
 for name,d in old.MODELS.items():
  H,a=d["H"],d["a"]
  actual=[]
  for qvec in d["q_vectors"]:
   z,chain=old.build_tor_chain(H,a,qvec)
   assert old.boundary(H,a,chain)==old.expected_boundary(z)
   mat=tuple(evaluate(chain,x,y) for x in CHARS[name] for y in CHARS[name])
   actual.append(mat)
  assert tuple(actual)==EXPECTED[name],(name,actual,EXPECTED[name])
  print(name,": independent AH.501 chains reproduce AH.516 matrices exactly.")
  print(name,": cycles =",len(actual),"; character-pair evaluations =",len(actual)*len(CHARS[name])**2)
 print("PASS: independent chain constructions agree on every F2 cup evaluation.")
 print("This cross-audit validates the Tor pairing matrices, but not generation of all H2(F2).")
if __name__=="__main__":main()
