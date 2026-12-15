import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
R=Path(__file__).resolve().parents[1]
C3=R/"certificados/borromean_stage383_lyndon_hall_degree3.json"
C4=R/"certificados/borromean_stage384_exponential_magnus_degree4.json"
OUT=R/"certificados/borromean_stage387_relation_syzygy_degree4.json"
B=["0001","0002","0011","0012","0021","0022","0102","0111","0112","0121","0122","0211","0212","0221","0222","1112","1122","1222"]
def add(d,k,v):
 d[k]=d.get(k,Q(0))+v
 if not d[k]:del d[k]
def ly(w):return all(w<w[i:] for i in range(1,len(w)))
def br(a,b):
 d={}
 for x,c in a.items():
  for y,e in b.items():add(d,x+y,c*e);add(d,y+x,-c*e)
 return d
def hall(w):
 if len(w)==1:return {w:Q(1)}
 i=next(i for i in range(1,len(w)) if ly(w[i:]))
 return br(hall(w[:i]),hall(w[i:]))
def rank(a):
 a=[[Q(x) for x in row] for row in a];m=len(a);n=len(a[0]);r=0
 for j in range(n):
  p=next((i for i in range(r,m) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];q=a[r][j];a[r]=[x/q for x in a[r]]
  for i in range(m):
   if i!=r and a[i][j]:
    q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  r+=1
 return r
def coords(poly,basis):
 words=["".join(x) for x in product("012",repeat=4)]
 a=[[Q(basis[w].get(m,0)) for w in B]+[Q(poly.get(m,0))] for m in words]
 r=0;piv=[]
 for j in range(len(B)):
  p=next((i for i in range(r,len(a)) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];q=a[r][j];a[r]=[x/q for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][j]:
    q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  piv.append(j);r+=1
 assert not any(all(row[j]==0 for j in range(len(B))) and row[-1] for row in a)
 v=[Q(0)]*len(B)
 for i,j in enumerate(piv):v[j]=a[i][-1]
 return v
def solve(cols,d):
 a=[[cols[j][i] for j in range(len(cols))]+[d[i]] for i in range(18)]
 r=0;piv=[];n=len(cols)
 for j in range(n):
  p=next((i for i in range(r,len(a)) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];q=a[r][j];a[r]=[x/q for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][j]:
    q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  piv.append(j);r+=1
 assert not any(all(row[j]==0 for j in range(n)) and row[-1] for row in a)
 z=[Q(0)]*n
 for i,j in enumerate(piv):z[j]=a[i][-1]
 return z
def enc(v):
 return {B[i]:(int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}") for i,x in enumerate(v) if x}
def main():
 c3=json.loads(C3.read_text());c4=json.loads(C4.read_text())
 basis={w:hall(w) for w in B}
 L=[]
 for rel in ("R1","R2"):
  p={}
  for w,k in c3["wirtinger_coordinates"][rel].items():
   for m,v in hall(w).items():add(p,m,Q(k)*v)
  L.append(p)
 # Six degree-four conjugation directions from the two independent initial relators.
 cols=[];names=[]
 for k,p in enumerate(L,1):
  for j in range(3):
   cols.append(coords(br({str(j):Q(1)},p),basis));names.append(f"[X{j+1},L{k}]")
 M=[[cols[j][i] for j in range(6)] for i in range(18)]
 assert rank(M)==6
 diffs={}
 for rn,cn in (("R1","r1"),("R2","r2"),("R3","r3")):
  raw=c4["comparisons_after_inverting_candidate_relators"][f"{rn} vs {cn}^-1"]["degree4_difference_R_minus_log_inverse_candidate"]
  diffs[rn]=[Q(raw.get(w,0)) for w in B]
 augmented={k:rank([row+[diffs[k][i]] for i,row in enumerate(M)]) for k in diffs}
 allrank=rank([row+[diffs[k][i] for k in ("R1","R2","R3")] for i,row in enumerate(M)])
 syz=[sum(diffs[k][i] for k in diffs) for i in range(18)]
 coeff=solve(cols,syz)
 assert augmented=={"R1":7,"R2":7,"R3":6} and allrank==7
 assert all(x.denominator==1 for x in coeff)
 assert coeff==[Q(0),Q(0),Q(-2),Q(-1),Q(1),Q(-1)]
 result={"stage":387,"method":"exact rational linear algebra in the degree-four Lyndon basis","degree3_relation_syzygy":{"coefficient_vector":[1,1,1],"identity":"L1+L2+L3=0","kernel_rank":1},"degree4_conjugation_ideal":{"generators":names,"rank":6},"individual_discrepancy_ranks_after_adjoining_to_ideal":augmented,"rank_after_adjoining_all_three_discrepancies":allrank,"lifted_syzygy_discrepancy":enc(syz),"lifted_syzygy_is_in_degree4_conjugation_ideal":True,"integer_decomposition_of_lifted_syzygy":{names[i]:int(x) for i,x in enumerate(coeff) if x},"quotient_interpretation":"Each individual discrepancy is nonzero modulo the degree-four conjugation ideal except D3, which is zero; the three discrepancy classes span a one-dimensional subspace of the quotient, and D1+D2+D3=0 in that quotient.","conclusion":"The unique degree-three syzygy among the three relator initials lifts without creating a new degree-four obstruction: its discrepancy is an integer combination of cross-relator conjugation directions, namely -2[X3,L1]-[X1,L2]+[X2,L2]-[X3,L2]. The residual quotient obstruction from the three matched relator discrepancies has dimension one.","limitations":"This resolves only the first syzygy at the degree-three-to-degree-four level and the associated linearized conjugation ideal. It does not classify all relation-module syzygies at higher degrees, nonlinear products, free-generator changes, Andrews-Curtis moves, normal-closure equality, or isomorphism of the presented groups."}
 assert json.loads(OUT.read_text())==result
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
