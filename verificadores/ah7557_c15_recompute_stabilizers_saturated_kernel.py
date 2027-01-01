#!/usr/bin/env python3
"""AH.7.557-C15: recompute stabilizer patterns with saturated M3 kernel."""
import importlib.util
from pathlib import Path
from itertools import product
from collections import Counter
spec=importlib.util.spec_from_file_location("audit544",Path("verificadores/ah7544_c15_stabilizer_subgroups.py"))
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
audit=a.audit;base=a.base
ZERO=(0,0,0,0)
def subgroup(H,p,B):
 c,b=p[:6],p[6:10];S=set()
 for m,n in a.RESIDUES:
  v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
  if not a.central(v,c):continue
  z=audit.mul((v,0),audit.phi((v,0),H,b,c),c)
  assert z[0]==ZERO
  if z[1]==0:S.add((m,n))
 assert (0,0) in S
 for x in S:
  for y in S:assert (x[0]^y[0],x[1]^y[1]) in S
 return frozenset(S)
def main():
 expected={1,2,4}
 for name,d in base.MODELS.items():
  B=a.KERNELS[name];counts=Counter();total=0
  for p in product((0,1),repeat=11):
   if not audit.valid(d["H"],d["a"],p):continue
   S=subgroup(d["H"],p,B);counts[len(S)]+=1;total+=1
  assert total==({"M1":128,"M2":64,"M3":64}[name])
  assert set(counts)<=expected
  print(name,"valid tuples",total,"subgroup-size frequencies",dict(sorted(counts.items())))
  print(name,"all realized subgroup patterns counted =",sum(counts.values()))
 print("PASS: subgroup patterns recomputed with corrected saturated kernels.")
 print("Scope: finite relation-valid class-two ansatz only.")
if __name__=="__main__":main()
