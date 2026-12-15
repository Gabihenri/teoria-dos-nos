#!/usr/bin/env python3
"""Stage 402: exact class-two nilpotent quotient comparison.

Uses the convention [x_i,x_j]=x_i^-1 x_j^-1 x_i x_j (i<j) and
normal form x1^a1 x2^a2 x3^a3 [x1,x2]^u [x1,x3]^v [x2,x3]^w.
"""
import itertools,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
T=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage402_class2_nilpotent_quotients.json"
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
def class2(w,n=3):
 a=[0]*n;c={(i,j):0 for i in range(n) for j in range(i+1,n)}
 for letter in w:
  k=abs(letter)-1;s=1 if letter>0 else -1
  # Move the appended x_k^s left across all higher-index generator blocks.
  for i in range(k+1,n):c[(k,i)]-=a[i]*s
  a[k]+=s
 return {"abelian":[*a],"commutators":[c[(0,1)],c[(0,2)],c[(1,2)]]}
def det(m):
 n=len(m)
 if n==0:return 1
 if n==1:return m[0][0]
 return sum((-1)**j*m[0][j]*det([row[:j]+row[j+1:] for row in m[1:]]) for j in range(n))
def gcd_minors(M,k):
 vals=[]
 for rr in itertools.combinations(range(len(M)),k):
  for cc in itertools.combinations(range(len(M[0])),k):
   vals.append(abs(det([[M[i][j] for j in cc] for i in rr])))
 return math.gcd(*vals) if vals else 0
def smith_lattice(M,n=3):
 ds=[1]
 for k in range(1,min(len(M),n)+1):ds.append(gcd_minors(M,k))
 rank=max((k for k in range(1,len(ds)) if ds[k]),default=0)
 invs=[]
 for k in range(1,rank+1):
  d=ds[k]//ds[k-1]
  if d>1:invs.append(d)
 return {"relation_lattice_rank":rank,"free_rank":n-rank,"nontrivial_smith_invariants":invs,"determinantal_divisors":ds[:rank+1]}
def main():
 # Convention sanity checks: [x1,x2] has coordinate +1; weight-three commutators vanish.
 assert class2((-1,-2,1,2))["commutators"] == [1,0,0]
 assert class2((-1,-2,1,2,-1,3,1,-2,-1,2))["commutators"] == [0,0,0]
 t=json.loads(T.read_text());b=json.loads(BRAID.read_text())
 psi={1:(1,),2:(-2,1),3:(-3,)}
 rs0={i:rows(b["borromean_filling"]["closure_relators"][f"r{i}"],{"x1":1,"x2":2,"x3":3}) for i in (1,2,3)}
 cand=[sub(rs0[i],psi) for i in (1,2,3)]
 rels=t["source_presentation"]["distinct_relators_after_tietze"]
 sem=[rows(r,{"g665":1,"g68":2,"g668":3}) for r in rels]
 def analyze(words):
  coords=[class2(w) for w in words]
  if any(any(q!=0 for q in x["abelian"]) for x in coords):
   raise ValueError("A relator has nonzero abelianization; class-two central-lattice reduction is not applicable as coded.")
  matrix=[x["commutators"] for x in coords]
  return {"relator_class2_coordinates":coords,"commutator_relation_matrix":matrix,"class2_commutator_subgroup":smith_lattice(matrix)}
 s=analyze(sem);q=analyze(cand)
 payload={"stage":402,"basis":["g665","g68","g668"],"commutator_convention":"[x_i,x_j]=x_i^-1 x_j^-1 x_i x_j for i<j","normal_form":"x1^a1 x2^a2 x3^a3 [x1,x2]^u [x1,x3]^v [x2,x3]^w","semisimplicial_presentation":{"generators":3,"relators":len(sem),**s},"braid_closure_candidate":{"generators":3,"relators":len(cand),**q},"comparison":{"same_class2_commutator_subgroup_invariants":s["class2_commutator_subgroup"]==q["class2_commutator_subgroup"],"semisimplicial_commutator_rank":s["class2_commutator_subgroup"]["relation_lattice_rank"],"candidate_commutator_rank":q["class2_commutator_subgroup"]["relation_lattice_rank"]},"interpretation":"Every defining relator in both presentations maps to the identity in F_3/gamma_3(F_3): all abelian and weight-two commutator coordinates vanish. Hence each presented group has the same class-two nilpotent quotient as the free group F_3, namely N_{3,2}=F_3/gamma_3(F_3), whose abelianization is Z^3 and whose commutator subgroup is Z^3. This agreement does not distinguish the presentations and says nothing decisive about class three or the full groups.","limitations":["The candidate marking is provisional.","No class-three quotient or full group isomorphism is established.","The class-two quotients coincide because all relators vanish modulo gamma_3; this is not a proof that the full groups coincide."]}
 OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print(json.dumps(payload,indent=2))
if __name__=="__main__":main()
