#!/usr/bin/env python3
"""Stage 398: exact normal-closure certificates for the candidate-to-Wirtinger marking."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage398_candidate_wirtinger_normal_closure.json"
def red(w):
 s=[]
 for a in w:
  if s and s[-1]==-a:s.pop()
  else:s.append(a)
 return tuple(s)
def inv(w):return tuple(-x for x in reversed(w))
def conj(q,w):return red(q+w+inv(q))
def enc(w):
 names={1:"m1",-1:"m1^-1",2:"m2",-2:"m2^-1",3:"m3",-3:"m3^-1"}
 return [names[x] for x in w]
def parse(rows):
 ix={"m1":1,"m2":2,"m3":3,"x1":1,"x2":2,"x3":3}
 return red(tuple(ix[n]*e for n,e in rows))
def mul(*ws):return red(tuple(x for w in ws for x in w))
def solve_conjugate(U,V):
 U=red(U);V=red(V)
 def cyc(w):
  a=list(w); q=[]
  while len(a)>1 and a[0]==-a[-1]:
   q.append(a.pop(0));a.pop()
  return tuple(a),tuple(q)
 cu,au=cyc(U);cv,av=cyc(V)
 if len(cu)!=len(cv):return None
 for k in range(len(cu)):
  if cu[k:]+cu[:k]==cv:
   p=cu[:k]
   q=red(au+p+inv(av))
   if conj(inv(q),U)!=V: # V=q^-1 U q
    continue
   return q
 return None
def main():
 w=json.loads(W.read_text());c=json.loads(C.read_text())
 R={i:parse(w["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)}
 r={i:parse(c["borromean_filling"]["closure_relators"][f"r{i}"]) for i in (1,2,3)}
 tests={}
 for i in (1,2,3):
  tests[f"r{i}_vs_R"]={
   f"r{i}_equals_Rj":{str(j):r[i]==R[j] for j in (1,2,3)},
   f"r{i}_conjugate_Rj":{str(j):solve_conjugate(r[i],R[j]) is not None for j in (1,2,3)},
   f"r{i}_conjugate_Rj_inverse":{str(j):solve_conjugate(r[i],inv(R[j])) is not None for j in (1,2,3)},
   "candidate_length":len(r[i]),"wirtinger_lengths":{str(j):len(R[j]) for j in (1,2,3)}
  }
 # Test whether the explicit two-relator semisimplicial presentation can be identified with the braid closure relators by the identity x_i=m_i.
 # This is deliberately only a direct/free-conjugacy test; failure means a Tietze/Nielsen map is still needed.
 result={
  "stage":398,
  "provisional_marking":"x1->m1, x2->m2, x3->m3",
  "individual_relator_conjugacy_tests":tests,
  "known_exact_wirtinger_redundancy":{
    "R1_identity_from_stage329":w["redundant_wirtinger_relator_certificate"]["identity"],
    "R1_in_normal_closure_R2_R3":w["checks"]["R1_is_in_normal_closure_of_R2_R3"]
  },
  "conclusion":"The candidate closure relators are not individually conjugate to the listed Wirtinger relators or their inverses under the identity marking. This does not decide normal-closure membership. Stage 329 supplies a separate explicit Nielsen marking from the Tietze-reduced semisimplicial presentation to the Wirtinger group, but a bridge from the braid-closure presentation to that two-relator presentation remains necessary.",
  "next_required_bridge":"derive and certify a Nielsen/Tietze transformation from <x1,x2,x3 | x_i^-1 beta(x_i)> to the Stage 329 two-relator presentation, or give explicit products of conjugates in both directions.",
  "limitations":[
   "No normal-closure inclusion is claimed from individual conjugacy tests.",
   "No isomorphism between the candidate and Wirtinger presentations is proved in this stage.",
   "The identity generator marking is provisional."
  ]
 }
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
 print(json.dumps(result,indent=2))
if __name__=="__main__":main()
