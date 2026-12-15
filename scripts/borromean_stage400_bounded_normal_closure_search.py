#!/usr/bin/env python3
"""Stage 400: bounded exact product-of-conjugates search in both directions.

A failed bounded search is explicitly inconclusive; only found identities are proofs.
"""
import json,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
T=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage400_bounded_normal_closure_search.json"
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
def enc(w,names):return [[names[abs(a)-1],1 if a>0 else -1] for a in w]
def words_upto(alphabet,n):
 out=[()]
 for k in range(1,n+1):out.extend(itertools.product(alphabet,repeat=k))
 return out
def atoms(relators,alphabet,conj_depth):
 qs=words_upto(alphabet,conj_depth)
 out=[]
 for label,r in relators.items():
  for sign in (1,-1):
   v=r if sign==1 else inv(r)
   for q in qs:
    z=red(q+v+inv(q))
    out.append((z,{"relator":label,"sign":sign,"conjugator":list(q)}))
 return out
def find_product(target,atoms,max_factors=2):
 # deterministic exhaustive exact search; allows repeated factors.
 for word,desc in atoms:
  if word==target:return [desc]
 table={}
 for word,desc in atoms:table.setdefault(word,desc)
 for (u,du),(v,dv) in itertools.product(atoms,repeat=2):
  if red(u+v)==target:return [du,dv]
 return None
def main():
 t=json.loads(T.read_text());b=json.loads(BRAID.read_text())
 psi={"m1":(1,),"m2":(-2,1),"m3":(-3,)}
 rs0={i:rows(b["borromean_filling"]["closure_relators"][f"r{i}"],{"x1":1,"x2":2,"x3":3}) for i in (1,2,3)}
 rs={i:sub(rs0[i],psi) for i in (1,2,3)}
 rels=t["source_presentation"]["distinct_relators_after_tietze"]
 A=rows(rels[0],{"g665":1,"g68":2,"g668":3})
 B=rows(rels[1],{"g665":1,"g68":2,"g668":3})
 alphabet=(1,-1,2,-2,3,-3)
 sem_atoms=atoms({"A":A,"B":B},alphabet,1)
 cand_atoms=atoms({f"r{i}":w for i,w in rs.items()},alphabet,1)
 forward={f"r{i}":find_product(w,sem_atoms) for i,w in rs.items()}
 reverse={k:find_product(w,cand_atoms) for k,w in {"A":A,"B":B}.items()}
 payload={
  "stage":400,
  "basis":["g665","g68","g668"],
  "transport":"x_i -> m_i -> (g665, g68^-1*g665, g668^-1)",
  "search_bounds":{"conjugator_word_length_at_most":1,"number_of_conjugate_factors_at_most":2,"relator_choices":"each relator and inverse","exact_free_reduction":True},
  "forward_membership_witnesses":{k:(None if v is None else v) for k,v in forward.items()},
  "reverse_membership_witnesses":{k:(None if v is None else v) for k,v in reverse.items()},
  "forward_all_found":all(v is not None for v in forward.values()),
  "reverse_all_found":all(v is not None for v in reverse.values()),
  "conclusion":"Any non-null entry is an exact product-of-conjugates certificate proving that target's normal-closure membership. Null means only that no witness was found within the stated finite bounds; it is not a non-membership proof.",
  "limitations":["Search is bounded to conjugators of length <=1 and products of <=2 conjugates.","No conclusion of equality of normal closures unless all six directional memberships are certified.","No isomorphism is inferred from partial witnesses."],
 }
 OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print(json.dumps(payload,indent=2))
if __name__=="__main__":main()
