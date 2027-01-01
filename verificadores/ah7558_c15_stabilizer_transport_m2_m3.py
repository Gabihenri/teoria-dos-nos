#!/usr/bin/env python3
"""AH.7.558-C15: covariance of stabilizer subgroups under M2-M3 transport."""
import importlib.util
from pathlib import Path
from itertools import product
spec=importlib.util.spec_from_file_location("tr",Path("verificadores/ah7553_c15_transport_central_parameters_m2_m3.py"))
tr=importlib.util.module_from_spec(spec);spec.loader.exec_module(tr)
spec2=importlib.util.spec_from_file_location("a544",Path("verificadores/ah7544_c15_stabilizer_subgroups.py"))
a=importlib.util.module_from_spec(spec2);spec2.loader.exec_module(a)
audit=tr.audit;base=tr.base
def stabilizer(H,p,B):
 c,b=p[:6],p[6:10];S=set()
 for m,n in a.RESIDUES:
  v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
  if not a.central(v,c):continue
  z=audit.mul((v,0),audit.phi((v,0),H,b,c),c)
  assert z[0]==(0,0,0,0)
  if z[1]==0:S.add((m,n))
 return frozenset(S)
def main():
 H2,aa2=base.MODELS["M2"]["H"],base.MODELS["M2"]["a"]
 H3,aa3=base.MODELS["M3"]["H"],base.MODELS["M3"]["a"]
 B2=a.KERNELS["M2"];B3=a.KERNELS["M3"]
 checked=0;by_size={}
 for p2 in product((0,1),repeat=11):
  if not audit.valid(H2,aa2,p2):continue
  p3=tr.transport(p2)
  assert audit.valid(H3,aa3,p3)
  S2=stabilizer(H2,p2,B2);S3=stabilizer(H3,p3,B3)
  assert S2==S3,(p2,p3,S2,S3)
  by_size[len(S2)]=by_size.get(len(S2),0)+1
  checked+=1
 assert checked==64
 assert by_size=={1:24,2:36,4:4}
 print("Transported admissible structures:",checked)
 print("Subgroup-coordinate equality under B3=P B2:", "PASS")
 print("Matched subgroup-size frequencies:",dict(sorted(by_size.items())))
 print("The equality is coordinate-level because the corrected M3 basis is exactly P times the M2 basis.")
 print("Scope: finite relation-valid class-two ansatz; not a classification of all extensions or H^2.")
if __name__=="__main__":main()
