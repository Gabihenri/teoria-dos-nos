#!/usr/bin/env python3
"""Stage 392: exact syzygy module of the truncated two-sided Magnus columns."""
import json
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage391_two_sided_magnus_ideal_degree5.json"
OUT=ROOT/"certificados/borromean_stage392_two_sided_syzygy_module_degree5.json"
N=5; ALPH="012"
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
 return [(u,v) for d in range(3) for i in range(d+1)
         for u in words_of_length(i) for v in words_of_length(d-i)]
def column(u,p,v):
 z={}
 for k,c in p.items():
  if k and len(u)+len(k)+len(v)<=N:add(z,u+k+v,c)
 return z
def coord_keys():
 return ["".join(x) for n in range(3,N+1) for x in product(ALPH,repeat=n)]
def matrix_for(cols,keys):
 return [[col.get(k,Q(0)) for col in cols] for k in keys]
def rref(A):
 a=[list(map(Q,row)) for row in A]
 m=len(a);n=len(a[0]) if m else 0;r=0;piv=[]
 for j in range(n):
  p=next((i for i in range(r,m) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r]
  q=a[r][j];a[r]=[x/q for x in a[r]]
  for i in range(m):
   if i!=r and a[i][j]:
    q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  piv.append(j);r+=1
  if r==m:break
 return a,piv
def rank(A):
 if not A:return 0
 return len(rref(A)[1])
def nullspace(A):
 rr,piv=rref(A);n=len(A[0]);free=[j for j in range(n) if j not in piv]
 basis=[]
 for f in free:
  v=[Q(0)]*n;v[f]=Q(1)
  for i,p in enumerate(piv):v[p]=-rr[i][f]
  basis.append(v)
 return basis,piv
def summarize_subset(cols,indices,keys):
 sub=[[row[j] for j in indices] for row in matrix_for(cols,keys)]
 return {"columns":len(indices),"rank":rank(sub),"nullity":len(indices)-rank(sub)}
def main():
 assert json.loads(PREV.read_text())["stage"]==391
 words=parse_words()
 gens=[]
 for label in ("R1","R2","R3","r1^-1","r2^-1","r3^-1"):
  word=words[label] if label in words else invword(words[label.replace("^-1","")])
  p=group_series(word);p.pop("",None)
  for u,v in multipliers():
   gens.append({"label":label,"u":u,"v":v,"degree":len(u)+len(v),"column":column(u,p,v)})
 keys=coord_keys();cols=[g["column"] for g in gens];A=matrix_for(cols,keys)
 basis,piv=nullspace(A);rk=len(piv)
 assert rk==75 and len(basis)==129,(rk,len(basis))
 relator_blocks={}
 for label in ("R1","R2","R3","r1^-1","r2^-1","r3^-1"):
  ix=[i for i,g in enumerate(gens) if g["label"]==label]
  relator_blocks[label]=summarize_subset(cols,ix,keys)
 degree_blocks={}
 for d in range(3):
  ix=[i for i,g in enumerate(gens) if g["degree"]==d]
  degree_blocks[str(d)]=summarize_subset(cols,ix,keys)
 # Kernel basis support statistics; these are exact rational syzygies of the truncated column map.
 syz=[]
 for bi,v in enumerate(basis):
  support=[i for i,x in enumerate(v) if x]
  labels=sorted({gens[i]["label"] for i in support})
  degrees=sorted({gens[i]["degree"] for i in support})
  syz.append({"basis_index":bi,"support_size":len(support),"relators_involved":labels,"multiplier_degrees_involved":degrees,
              "coefficients":[{"column":i,"relator":gens[i]["label"],"left":gens[i]["u"],"right":gens[i]["v"],"multiplier_degree":gens[i]["degree"],"coefficient":str(v[i])} for i in support]})
 # Determine whether each individual relator's 34 columns have internal relations.
 mixed=sum(1 for x in syz if len(x["relators_involved"])>1)
 result={"stage":392,"method":"exact rational RREF and nullspace of the full 351-by-204 truncated two-sided Magnus column matrix through degree five",
 "ambient_dimension":len(keys),"generator_count":len(gens),"column_matrix_rank":rk,"syzygy_module_dimension":len(basis),
 "columns_per_relator":34,"relator_block_ranks":relator_blocks,"multiplier_degree_blocks":degree_blocks,
 "kernel_basis_mixed_relator_count":mixed,"intersection_dimension_of_the_two_68_dimensional_ideals":68+68-rk,"kernel_basis":syz,
 "interpretation":"The kernel is the complete vector-space syzygy space among the selected two-sided monomial columns in the degree-3-through-5 truncation. It records all exact rational linear dependencies among these 204 columns, including dependencies mixing different relators and multiplier degrees.",
 "limitations":"This is the kernel of a finite truncated linear map, not a presentation of the full noncommutative syzygy module over the free associative algebra. A chosen nullspace basis is not canonical; its support statistics depend on the RREF basis. It does not establish integral group-ring identities, equality or inequality of normal closures, or group non-isomorphism."}
 if OUT.exists():assert json.loads(OUT.read_text())==result,"certificate mismatch"
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()

# Trigger Stage 392 exact nullspace verification.
