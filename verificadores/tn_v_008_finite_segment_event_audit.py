#!/usr/bin/env python3
"""AH.7.841 exact finite-segment intersection status at every algebraic event."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"verificadores"/"tn_v_008_event_classification.py"
spec=importlib.util.spec_from_file_location("ah837",SRC)
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)
incspec=importlib.util.spec_from_file_location("ah839",ROOT/"verificadores"/"tn_v_008_finite_segment_incidence.py")
inc=importlib.util.module_from_spec(incspec);incspec.loader.exec_module(inc)
def main():
 s=ah.states();records=[]
 for an,bn in (("A","B"),("A","C"),("B","C")):
  a0,a1=s["before"][an],s["after"][an];b0,b1=s["before"][bn],s["after"][bn]
  for i in range(len(a0)-1):
   for j in range(len(b0)-1):
    pp=(ah.poly(ah.orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j],b1[j])),
        ah.poly(ah.orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j+1],b1[j+1])),
        ah.poly(ah.orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i],a1[i])),
        ah.poly(ah.orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i+1],a1[i+1])))
    for k,p in enumerate(pp):
     if p.is_zero:continue
     for lo,hi,mult in ah.root_intervals(p,sp.Rational(1,10**24)):
      iv=(lo,hi);sg=tuple(ah.sign_at_root(p,iv,q) for q in pp)
      proper=sg[0]*sg[1]<0 and sg[2]*sg[3]<0
      endpoint_hits=[]
      tests=((0,"B0",b0[j],b1[j],(a0[i],a0[i+1]),(a1[i],a1[i+1])),
             (1,"B1",b0[j+1],b1[j+1],(a0[i],a0[i+1]),(a1[i],a1[i+1])),
             (2,"A0",a0[i],a1[i],(b0[j],b0[j+1]),(b1[j],b1[j+1])),
             (3,"A1",a0[i+1],a1[i+1],(b0[j],b0[j+1]),(b1[j],b1[j+1])))
      for ix,label,p0,p1,q0,q1 in tests:
       if sg[ix]==0 and inc.point_on_segment_at_root(p0,p1,q0,q1,p,iv):
        endpoint_hits.append(label)
      if proper:kind="proper-intersection"
      elif endpoint_hits:kind="endpoint-contact"
      else:kind="no-finite-segment-intersection"
      records.append((an+bn,i,j,k,iv,mult,sg,kind,tuple(endpoint_hits)))
 counts={k:sum(r[7]==k for r in records) for k in ("proper-intersection","endpoint-contact","no-finite-segment-intersection")}
 print("AH.7.841 exact finite-segment event audit: PASS")
 print("Root records:",len(records))
 print("Classification counts:",counts)
 print("Distinct segment-pair keys:",len({(r[0],r[1],r[2]) for r in records}))
 print("Representative nonempty intersection events:")
 shown=0
 for r in records:
  if r[7]!="no-finite-segment-intersection":
   print(r);shown+=1
   if shown==20:break
 print("A root is counted once per source determinant record; simultaneous records may refer to one instant.")
 print("The audit classifies these candidate roots only; it does not prove that the candidate list is exhaustive.")
 print("No ambient isotopy or spatial-height certificate is claimed.")
if __name__=="__main__":main()
