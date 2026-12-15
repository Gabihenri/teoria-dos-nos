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
def summarize_subset(A,indices):
 sub=[[row[j] for j in indices] for row in A]
 rk=rank(sub)
 return {"columns":len(indices),"rank":rk,"nullity":len(indices)-rk}
def sparse_relation(v,gens):
 return [{"column":i,"relator":gens[i]["label"],"left":gens[i]["u"],"right":gens[i]["v"],
          "multiplier_degree":gens[i]["degree"],"coefficient":str(x)}
         for i,x in enumerate(v) if x]
def main():
 assert json.loads(PREV.read_text())["stage"]==391
 words=parse_words();gens=[]
 labels=("R1","R2","R3","r1^-1","r2^-1","r3^-1")
 for label in labels:
  word=words[label] if label in words else invword(words[label.replace("^-1","")])
  p=group_series(word);p.pop("",None)
  for u,v in multipliers():
   gens.append({"label":label,"u":u,"v":v,"degree":len(u)+len(v),"column":column(u,p,v)})
 keys=coord_keys();cols=[g["column"] for g in gens];A=matrix_for(cols,keys)
 Widx=list(range(102));Cidx=list(range(102,204))
 WA=[[row[j] for j in Widx] for row in A];CA=[[row[j] for j in Cidx] for row in A]
 Wrank=rank(WA);Crank=rank(CA)
 basis,piv=nullspace(A);rk=len(piv)
 assert (Wrank,Crank,rk,len(basis))==(68,68,75,129),(Wrank,Crank,rk,len(basis))
 # Map each full syzygy to its common image in the intersection of the two column spaces.
 image_cols=[]
 for v in basis:
  image={}
  for j,x in enumerate(v[:102]):
   if x:
    for k,c in cols[j].items():add(image,k,x*c)
  image_cols.append([image.get(k,Q(0)) for k in keys])
 image_matrix=[[image_cols[j][i] for j in range(len(image_cols))] for i in range(len(keys))]
 cross_indices=rref(image_matrix)[1]
 cross_basis=[basis[i] for i in cross_indices]
 intersection_rank=len(cross_indices)
 assert intersection_rank==61,intersection_rank
 relator_blocks={}
 for pos,label in enumerate(labels):
  ix=[i for i,g in enumerate(gens) if g["label"]==label]
  relator_blocks[label]=summarize_subset(A,ix)
 degree_blocks={}
 for d in range(3):
  ix=[i for i,g in enumerate(gens) if g["degree"]==d]
  degree_blocks[str(d)]=summarize_subset(A,ix)
 label_degree_blocks={}
 for label in labels:
  label_degree_blocks[label]={}
  for d in range(3):
   ix=[i for i,g in enumerate(gens) if g["label"]==label and g["degree"]==d]
   label_degree_blocks[label][str(d)]=summarize_subset(A,ix)
 # Every cross representative has nonzero coordinates in both presentation blocks.
 cross_sparse=[sparse_relation(v,gens) for v in cross_basis]
 assert all(any(x["column"]<102 for x in rel) and any(x["column"]>=102 for x in rel) for rel in cross_sparse)
 result={"stage":392,"method":"exact rational RREF and nullspace of the combined 351-by-204 two-sided Magnus column map through degree five",
 "ambient_dimension":len(keys),"generator_count":len(gens),"columns_per_presentation":102,
 "presentation_ranks":{"Wirtinger":Wrank,"candidate_inverses":Crank,"combined":rk},
 "full_kernel_dimension":len(basis),"internal_kernel_dimensions":{"Wirtinger":102-Wrank,"candidate_inverses":102-Crank},
 "intersection_dimension":intersection_rank,"cross_syzygy_quotient_dimension":len(basis)-(102-Wrank)-(102-Crank),
 "relator_block_ranks":relator_blocks,"multiplier_degree_blocks":degree_blocks,"label_by_degree_blocks":label_degree_blocks,
 "cross_syzygy_basis":cross_sparse,
 "interpretation":"The two truncated two-sided ideals each have dimension 68 and their intersection has dimension 61 inside the 351-dimensional ambient space. The combined 204-column map has rank 75 and kernel dimension 129: 34 internal dependencies from each presentation plus 61 independent cross-presentation syzygies. The stored cross basis is obtained by mapping the full kernel to the common image and selecting independent representatives, so it describes a basis of the intersection modulo internal kernel relations.",
 "limitations":"This is a finite vector-space syzygy calculation in the degree-3-through-5 truncation over Q, not a presentation of the full noncommutative syzygy module over the free associative algebra. It does not establish integral group-ring identities, equality or inequality of normal closures, or group non-isomorphism."}
 if OUT.exists():assert json.loads(OUT.read_text())==result,"certificate mismatch"
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()

# Final CI pin after all stage documentation and indexes were committed.
