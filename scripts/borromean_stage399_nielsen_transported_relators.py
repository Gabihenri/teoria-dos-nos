#!/usr/bin/env python3
"""Stage 399: transport braid-closure relators through the certified Nielsen marking."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
T=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage399_nielsen_transported_relators.json"
def red(w):
 out=[]
 for a in w:
  if out and out[-1]==-a:out.pop()
  else:out.append(a)
 return tuple(out)
def inv(w):return tuple(-a for a in reversed(w))
def sub(w,m):
 out=[]
 for a in w:
  z=m[abs(a)]
  out.extend(z if a>0 else inv(z))
 return red(out)
def conj(q,w):return red(q+w+inv(q))
def cyclic_core(w):
 a=list(red(w));q=[]
 while len(a)>1 and a[0]==-a[-1]:
  q.append(a.pop(0));a.pop()
 return tuple(a),tuple(q)
def conjugator(u,v):
 cu,au=cyclic_core(u);cv,av=cyclic_core(v)
 if len(cu)!=len(cv):return None
 for k in range(len(cu)):
  if cu[k:]+cu[:k]==cv:
   q=red(au+cu[:k]+inv(av))
   if conj(inv(q),u)==v:return q
 return None
def from_rows(rows,ix):
 return red(tuple(ix[n]*int(e) for n,e in rows))
def main():
 t=json.loads(T.read_text());b=json.loads(BRAID.read_text())
 # Stage 329 inverse Nielsen map psi: m -> g basis.
 psi={"m1":[("g665",1)],"m2":[("g68",-1),("g665",1)],"m3":[("g668",-1)]}
 # Re-encode the three g generators by 1,2,3 for compact free-word arithmetic.
 gi={"g665":1,"g68":2,"g668":3}
 psi_num={i:red(tuple(gi[n]*e for n,e in psi[m])) for i,m in enumerate(("m1","m2","m3"),1)}
 # Candidate closure relators are x_i^-1 beta(x_i); replace x_i by m_i,
 # then transport m_i to g words using the certified inverse Nielsen map.
 mi={"m1":1,"m2":2,"m3":3}
 rs={i:from_rows(b["borromean_filling"]["closure_relators"][f"r{i}"],mi) for i in (1,2,3)}
 transported={i:sub(rs[i],psi_num) for i in (1,2,3)}
 ab=t["source_presentation"]["distinct_relators_after_tietze"]
 A=from_rows(ab[0],{"g68":2,"g665":1,"g668":3})
 relB=from_rows(ab[1],{"g68":2,"g665":1,"g668":3})
 targets={"A":A,"B":relB}
 comparisons={}
 for i,w in transported.items():
  comparisons[f"r{i}"]={
   "length":len(w),
   "cyclically_reduced_length":len(cyclic_core(w)[0]),
   "equal":{k:w==v for k,v in targets.items()},
   "conjugate":{k:conjugator(w,v) is not None for k,v in targets.items()},
   "conjugate_inverse":{k:conjugator(w,inv(v)) is not None for k,v in targets.items()},
   "word":[[("g665","g68","g668")[abs(x)-1],1 if x>0 else -1] for x in w]
  }
 payload={
  "stage":399,
  "transport":"x_i -> m_i -> psi(m_i) in the Stage 329 Tietze basis (g665,g68,g668)",
  "psi":"m1->g665; m2->g68^-1*g665; m3->g668^-1",
  "stage329_phi_psi_inverse_check":t["free_group_automorphism"]["phi_psi_are_mutual_inverses"],
  "stage318_distinct_relators":2,
  "stage329_source_relators":ab,
  "candidate_relator_transport":comparisons,
  "conclusion":"The candidate closure relators have been transported into the certified Stage 329 free basis. The tests decide only equality or individual conjugacy with the two displayed semisimplicial relators and their inverses. Failure does not decide membership in their normal closure or equality of normal closures.",
  "limitations":[
   "No normal-closure membership algorithm or product-of-conjugates certificate is supplied.",
   "The candidate-to-Wirtinger generator marking remains provisional.",
   "The Stage 329 algebraic isomorphism applies to the semisimplicial presentation, not automatically to the closed-braid candidate presentation."
  ],
  "next":"If direct conjugacy fails, construct explicit products of conjugates of A,B and their inverses for each transported r_i, and conversely express A,B in the normal closure of the transported candidate relators; otherwise investigate a non-identity Nielsen marking."
 }
 OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print(json.dumps(payload,indent=2))
if __name__=="__main__":main()
