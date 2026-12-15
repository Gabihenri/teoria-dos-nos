#!/usr/bin/env python3
"""Stage 393: residual quotient representatives and degree-six extension."""
import json
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ as SYMPY_QQ
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage392_two_sided_syzygy_module_degree5.json"
OUT=ROOT/"certificados/borromean_stage393_residual_quotients_degree6.json"
N=6; ALPH="012"
def add(d,k,v):
 d[k]=d.get(k,Q(0))+v
 if not d[k]:del d[k]
def mul(a,b):
 z={}
 for x,c in a.items():
  for y,e in b.items():
   if len(x)+len(y)<=N:add(z,x+y,c*e)
 return z
def expword(word):
 p={"":Q(1)}
 for g,e in word:
  f={"":Q(1)}
  for n in range(1,N+1):f[str(g)*n]=Q(e**n,factorial(n))
  p=mul(p,f)
 return p
def invword(w):return [(g,-e) for g,e in reversed(w)]
def parse_words():
 w=json.loads(W.read_text());c=json.loads(C.read_text())
 wr=w["target_presentation"]["relators"]
 cr={n:[[g.replace("x","m"),e] for g,e in v] for n,v in c["borromean_filling"]["closure_relators"].items()}
 return {**wr,**cr}
def group_series(word):
 return expword([(str(["m1","m2","m3"].index(g)),e) for g,e in word])
def words_of_length(n):
 if n==0:return [""]
 return ["".join(x) for x in product(ALPH,repeat=n)]
def multipliers():
 return [(u,v) for d in range(4) for i in range(d+1)
         for u in words_of_length(i) for v in words_of_length(d-i)]
def column(u,p,v):
 z={}
 for k,c in p.items():
  if k and len(u)+len(k)+len(v)<=N:add(z,u+k+v,c)
 return z
def coord_keys(maxdeg=N):
 return ["".join(x) for n in range(3,maxdeg+1) for x in product(ALPH,repeat=n)]
def matrix(cols,keys):
 return [[col.get(k,Q(0)) for col in cols] for k in keys]
def domain_matrix(A):
 return DomainMatrix.from_list([[SYMPY_QQ(int(x.numerator),int(x.denominator)) for x in row] for row in A],SYMPY_QQ)
def rank_exact(A):
 if not A or not A[0]:return 0
 return domain_matrix(A).rank()
def independent_columns(A):
 # Pivot columns of exact RREF give a basis without repeated rank computations.
 if not A or not A[0]:return []
 _,pivots=domain_matrix(A).rref()
 return list(pivots)
def sparse_vec(v,keys):
 return [{"word":k,"coefficient":str(x)} for k,x in zip(keys,v) if x]
def main():
 prev=json.loads(PREV.read_text())
 assert prev["stage"]==392 and prev["intersection_dimension"]==61
 words=parse_words(); labels=("R1","R2","R3","r1^-1","r2^-1","r3^-1")
 gens=[]
 for label in labels:
  word=words[label] if label in words else invword(words[label.replace("^-1","")])
  p=group_series(word);p.pop("",None)
  for u,v in multipliers():
   gens.append({"label":label,"u":u,"v":v,"degree":len(u)+len(v),"column":column(u,p,v)})
 keys=coord_keys(); cols=[g["column"] for g in gens]
 A=matrix(cols,keys); Widx=list(range(426)); Cidx=list(range(426,852))
 WA=[[row[j] for j in Widx] for row in A]; CA=[[row[j] for j in Cidx] for row in A]
 ranks={"Wirtinger":rank_exact(WA),"candidate_inverses":rank_exact(CA),"combined":rank_exact(A)}
 assert (len(gens),len(keys))==(852,1080)
 intersection=ranks["Wirtinger"]+ranks["candidate_inverses"]-ranks["combined"]
 # Find explicit complements: independent W columns, then C columns extending their span, and vice versa.
 wbase=independent_columns(WA)
 cbase_positions=independent_columns(CA)
 cbase=[Cidx[p] for p in cbase_positions]
 wplusc_positions=independent_columns([[row[j] for j in wbase+Cidx] for row in A])
 cplusw_positions=independent_columns([[row[j] for j in cbase+Widx] for row in A])
 wplusc_actual=[(wbase+Cidx)[p] for p in wplusc_positions]
 cplusw_actual=[(cbase+Widx)[p] for p in cplusw_positions]
 # The new actual columns in each extension represent bases modulo the other ideal.
 c_res=[j for j in wplusc_actual if j in Cidx]
 w_res=[j for j in cplusw_actual if j in Widx]
 assert len(c_res)==ranks["combined"]-ranks["Wirtinger"]
 assert len(w_res)==ranks["combined"]-ranks["candidate_inverses"]
 # Prefix-degree ranks expose the associated filtration growth.
 filtration={}
 for d in range(3,N+1):
  prefix=[i for i,k in enumerate(keys) if len(k)<=d]
  sub=[[row[j] for j in range(len(gens))] for row in [A[i] for i in prefix]]
  wsub=[[row[j] for j in Widx] for row in sub]
  csub=[[row[j] for j in Cidx] for row in sub]
  filtration[str(d)]={"Wirtinger_rank":rank_exact(wsub),"candidate_rank":rank_exact(csub),
    "combined_rank":rank_exact(sub)}
  filtration[str(d)]["intersection_dimension"]=filtration[str(d)]["Wirtinger_rank"]+filtration[str(d)]["candidate_rank"]-filtration[str(d)]["combined_rank"]
 result={"stage":393,"method":"exact rational DomainMatrix ranks for all two-sided monomial multipliers of total degree <=3; Magnus truncation through degree 6",
 "ambient_dimension":len(keys),"ambient_degrees":[3,4,5,6],"columns_per_presentation":len(Widx),
 "presentation_ranks":ranks,"intersection_dimension":intersection,
 "residual_dimensions":{"candidate_mod_intersection":ranks["combined"]-ranks["Wirtinger"],
 "Wirtinger_mod_intersection":ranks["combined"]-ranks["candidate_inverses"]},
 "filtration_prefix_ranks":filtration,
 "candidate_residual_representatives":[{"column":j,"relator":gens[j]["label"],"left":gens[j]["u"],"right":gens[j]["v"],"multiplier_degree":gens[j]["degree"],"vector":sparse_vec([cols[j].get(k,Q(0)) for k in keys],keys)} for j in c_res],
 "wirtinger_residual_representatives":[{"column":j,"relator":gens[j]["label"],"left":gens[j]["u"],"right":gens[j]["v"],"multiplier_degree":gens[j]["degree"],"vector":sparse_vec([cols[j].get(k,Q(0)) for k in keys],keys)} for j in w_res],
 "interpretation":"The residual representatives are explicit columns whose classes form bases of the two quotient spaces modulo the intersection, obtained by exact greedy column-basis extension. Prefix ranks show at which filtration degree new dimensions appear.",
 "limitations":"The computation concerns only the rational two-sided Magnus ideals generated by the selected six relator series, with monomial multipliers of total degree at most three, truncated to homogeneous degrees 3 through 6. It is not the full noncommutative ideal or syzygy module and does not decide equality of normal closures or isomorphism of groups."}
 if OUT.exists():assert json.loads(OUT.read_text())==result,"certificate mismatch"
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
