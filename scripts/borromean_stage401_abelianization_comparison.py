#!/usr/bin/env python3
"""Stage 401: exact abelianization invariants of the two marked presentations."""
import itertools,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
T=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage401_abelianization_comparison.json"
def red(w):
 o=[]
 for a in w:
  if o and o[-1]==-a:o.pop()
  else:o.append(a)
 return tuple(o)
def inv(w):return tuple(-a for a in reversed(w))
def sub(w,m):
 z=[]
 for a in w:z.extend(m[abs(a)] if a>0 else inv(m[abs(a)]))
 return red(z)
def rows(r,ix):return red(tuple(ix[n]*int(e) for n,e in r))
def expvec(w,n=3):
 v=[0]*n
 for a in w:v[abs(a)-1]+=1 if a>0 else -1
 return v
def det(m):
 n=len(m)
 if n==0:return 1
 if n==1:return m[0][0]
 return sum(((-1)**j)*m[0][j]*det([row[:j]+row[j+1:] for row in m[1:]]) for j in range(n))
def minors_gcd(M,k):
 vals=[]
 for rr in itertools.combinations(range(len(M)),k):
  for cc in itertools.combinations(range(len(M[0])),k):
   vals.append(abs(det([[M[i][j] for j in cc] for i in rr])))
 return math.gcd(*vals) if vals else 0
def abelianization(M,n=3):
 ds=[1]
 for k in range(1,min(len(M),n)+1):ds.append(minors_gcd(M,k))
 rank=max((k for k in range(1,len(ds)) if ds[k]!=0),default=0)
 invs=[]
 for k in range(1,rank+1):
  d=ds[k]//ds[k-1]
  if d>1:invs.append(d)
 return {"exponent_sum_matrix":M,"rank_over_Q":rank,"free_rank":n-rank,"nontrivial_smith_invariants":invs,"gcd_determinantal_divisors":[ds[k] for k in range(rank+1)]}
def main():
 t=json.loads(T.read_text());b=json.loads(BRAID.read_text())
 psi={1:(1,),2:(-2,1),3:(-3,)}
 rs0={i:rows(b["borromean_filling"]["closure_relators"][f"r{i}"],{"x1":1,"x2":2,"x3":3}) for i in (1,2,3)}
 cand=[sub(rs0[i],psi) for i in (1,2,3)]
 rels=t["source_presentation"]["distinct_relators_after_tietze"]
 sem=[rows(r,{"g665":1,"g68":2,"g668":3}) for r in rels]
 Msem=[expvec(w) for w in sem]; Mcand=[expvec(w) for w in cand]
 payload={
 "stage":401,"basis":["g665","g68","g668"],
 "marking":"same provisional transport as Stages 399-400",
 "semisimplicial_presentation":{"generators":3,"relators":2,"abelianization":abelianization(Msem)},
 "braid_closure_candidate":{"generators":3,"relators":3,"abelianization":abelianization(Mcand)},
 "comparison":{"abelianizations_equal":(abelianization(Msem)["free_rank"],abelianization(Msem)["nontrivial_smith_invariants"])==(abelianization(Mcand)["free_rank"],abelianization(Mcand)["nontrivial_smith_invariants"]),"both_free_rank_three":abelianization(Msem)["free_rank"]==3 and abelianization(Mcand)["free_rank"]==3},
 "interpretation":"Abelianization is a necessary isomorphism invariant. A mismatch would obstruct group isomorphism; a match does not prove isomorphism or equality of normal closures.",
 "limitations":["The candidate generator marking remains provisional.","No nilpotent quotient, Alexander module, or full group isomorphism is established in this stage."]
 }
 OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print(json.dumps(payload,indent=2))
if __name__=="__main__":main()
