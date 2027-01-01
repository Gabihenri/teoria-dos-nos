#!/usr/bin/env python3
"""AH.7.605-C15: compatibility of translated-support equivalence with orientation reversal."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
eq=runpy.run_path(str(ROOT/"verificadores/ah7595_c15_support_equivalence_axioms.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
MODELS=eq["MODELS"]; edges_fn=eq["edges_fn"]
primitive=eq["canonical_direction"]; align=base["translation_alignment"]

def reverse_record(s):
 p,q,d,I=s
 return (q,p,tuple(-x for x in d),(-I[1],-I[0]))

def unoriented_direction(d):
 c=primitive(d)
 return c

def oriented_equivalent(A,B):
 p,q,d,_=A; p2,q2,d2,_=B
 if unoriented_direction(d)!=unoriented_direction(d2):
  return False
 # The support is a line; either orientation of the second direction is allowed.
 return align(p,p2,d) is not None

def build(H):
 out=[]
 for p,q in edges_fn(H):
  d=primitive(tuple(q[i]-p[i] for i in range(4)))
  out.append((p,q,d,base["line_interval"](p,q,d)))
 return out

def main():
 for name,(H,a) in MODELS.items():
  segs=build(H)
  tested=0
  for i,A in enumerate(segs):
   Ar=reverse_record(A)
   assert oriented_equivalent(A,A)
   assert oriented_equivalent(A,Ar)
   assert oriented_equivalent(Ar,A)
   for B in segs:
    B_r=reverse_record(B)
    x=oriented_equivalent(A,B)
    # Reversing either or both records must not change the unoriented support relation.
    assert x==oriented_equivalent(Ar,B),(name,i,"reverse first")
    assert x==oriented_equivalent(A,B_r),(name,i,"reverse second")
    assert x==oriented_equivalent(Ar,B_r),(name,i,"reverse both")
    tested+=3
  # Canonical support relation from AH.595 agrees with the orientation-free relation.
  for A in segs:
   for B in segs:
    assert eq["support_equivalent"](A,B)==oriented_equivalent(A,B)
  print(f"{name}: {len(segs)} segments; {tested} reversal-invariance comparisons; oriented/unoriented relations agree.")
 print("PASS: support equivalence is invariant under reversing either segment orientation.")
 print("Scope: finite AH.583 segment records and exact AH.594 integer-translation alignment; no global 1-skeleton completeness claim.")

if __name__=="__main__":main()
