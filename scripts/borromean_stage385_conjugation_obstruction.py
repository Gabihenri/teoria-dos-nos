import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
R=Path(__file__).resolve().parents[1]
c3=json.loads((R/"certificados/borromean_stage383_lyndon_hall_degree3.json").read_text())
c4=json.loads((R/"certificados/borromean_stage384_exponential_magnus_degree4.json").read_text())
out=R/"certificados/borromean_stage385_conjugation_obstruction_degree4.json"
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
 a=[[Q(x) for x in r] for r in a];m=len(a);n=len(a[0]);r=0
 for j in range(n):
  p=next((i for i in range(r,m) if a[i][j]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];q=a[r][j];a[r]=[x/q for x in a[r]]
  for i in range(m):
   if i!=r and a[i][j]:
    q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  r+=1
 return r
def coords(p,basis):
 mons=[''.join(x) for x in product('012',repeat=4)]
 A=[[Q(basis[w].get(m,0)) for w in B]+[Q(p.get(m,0))] for m in mons]
 r=0;piv=[]
 for j in range(len(B)):
  k=next((i for i in range(r,len(A)) if A[i][j]),None)
  if k is None:continue
  A[r],A[k]=A[k],A[r];q=A[r][j];A[r]=[x/q for x in A[r]]
  for i in range(len(A)):
   if i!=r and A[i][j]:
    q=A[i][j];A[i]=[x-q*y for x,y in zip(A[i],A[r])]
  piv.append(j);r+=1
 assert not any(all(not row[j] for j in range(len(B))) and row[-1] for row in A)
 v=[Q(0)]*len(B)
 for i,j in enumerate(piv):v[j]=A[i][-1]
 return v
def sf(v):return {B[i]:(int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}") for i,x in enumerate(v) if x}
def main():
 b3={w:hall(w) for w in c3["basis_lyndon_words"]}
 b4={w:hall(w) for w in B};tests={}
 for Rn,rn in c3["relator_correspondence"].items():
  L={}
  for w,a in c3["wirtinger_coordinates"][Rn].items():
   for m,z in b3[w].items():add(L,m,Q(a)*z)
  dc=c4["comparisons_after_inverting_candidate_relators"][Rn+" vs "+rn+"^-1"]["degree4_difference_R_minus_log_inverse_candidate"]
  cols=[]
  for j in range(3):
   p=br({str(j):Q(1)},L);cols.append(coords(p,b4))
  d=[Q(dc.get(w,0)) for w in B]
  M=[[cols[j][i] for j in range(3)] for i in range(18)]
  rr=rank(M);ra=rank([row+[d[i]] for i,row in enumerate(M)])
  assert (rr,ra)==(3,4)
  tests[Rn+" vs "+rn+"^-1"]={"degree3_leading_class":c3["wirtinger_coordinates"][Rn],"degree4_discrepancy":dc,"conjugation_shift_basis_columns":{"conjugator_X"+str(j+1):sf(cols[j]) for j in range(3)},"rank_of_conjugation_shift_space":rr,"rank_after_adding_discrepancy":ra,"discrepancy_in_conjugation_shift_space":False}
 result={"stage":385,"method":"exact rational linear algebra in the degree-four Lyndon basis","conjugation_formula":"log(g w g^-1)=exp(ad(log(g)))(log(w)); degree-four change for log(w)=L3+L4+... is [a1,L3]","basis_lyndon_words_degree4":B,"relator_correspondence":c3["relator_correspondence"],"individual_relator_tests":tests,"conclusion":"Each degree-four discrepancy lies outside the space of shifts possible by conjugating that individual relator while keeping the generator marking fixed.","limitations":"This does not exclude products by conjugates of other relators, changes of generating set, Nielsen or Andrews-Curtis moves, or other transformations of a normal generating set. It does not prove inequality of normal closures or presented groups."}
 assert json.loads(out.read_text())==result
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
