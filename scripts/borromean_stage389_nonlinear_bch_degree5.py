#!/usr/bin/env python3
"""Stage 389: degree-five exponential Magnus comparison and linearized ideal test."""
import json
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage389_magnus_degree5.json"
ALPH="012";N=5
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
def logseries(p):
 u=dict(p);u.pop("",None)
 out={};power={"":Q(1)}
 for k in range(1,N+1):
  power=mul(power,u);coef=Q(1 if k%2 else -1,k)
  for w,v in power.items():add(out,w,coef*v)
 return out
def homogeneous(p,n):return {w:v for w,v in p.items() if len(w)==n}
def ly(w):return all(w<w[i:] for i in range(1,len(w)))
def bracket(a,b):
 z={}
 for x,c in a.items():
  for y,e in b.items():add(z,x+y,c*e);add(z,y+x,-c*e)
 return z
def hall(w):
 if len(w)==1:return {w:Q(1)}
 i=next(i for i in range(1,len(w)) if ly(w[i:]))
 return bracket(hall(w[:i]),hall(w[i:]))
def coords(p,basis,n):
 mons=["".join(x) for x in product(ALPH,repeat=n)]
 A=[[Q(basis[j].get(m,0)) for j in range(len(basis))]+[Q(p.get(m,0))] for m in mons]
 row=0;piv=[]
 for col in range(len(basis)):
  k=next((i for i in range(row,len(A)) if A[i][col]),None)
  if k is None:continue
  A[row],A[k]=A[k],A[row];v=A[row][col];A[row]=[x/v for x in A[row]]
  for i in range(len(A)):
   if i!=row and A[i][col]:
    q=A[i][col];A[i]=[x-q*y for x,y in zip(A[i],A[row])]
  piv.append(col);row+=1
 if any(all(r[j]==0 for j in range(len(basis))) and r[-1] for r in A):raise AssertionError("not in free Lie subspace")
 z=[Q(0)]*len(basis)
 for i,j in enumerate(piv):z[j]=A[i][-1]
 return z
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
def encode(v,words):
 return {words[i]:(int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}") for i,x in enumerate(v) if x}
def inverse_word(w):return [(g,-e) for g,e in reversed(w)]
def main():
 w=json.loads(W.read_text());c=json.loads(C.read_text())
 wr=w["target_presentation"]["relators"]
 cr={n:[[g.replace("x","m"),e] for g,e in v] for n,v in c["borromean_filling"]["closure_relators"].items()}
 words={**wr,**cr}
 B3=["".join(x) for x in product(ALPH,repeat=3) if ly("".join(x))]
 B4=["".join(x) for x in product(ALPH,repeat=4) if ly("".join(x))]
 B5=["".join(x) for x in product(ALPH,repeat=5) if ly("".join(x))]
 assert (len(B3),len(B4),len(B5))==(8,18,48)
 bases={3:[hall(x) for x in B3],4:[hall(x) for x in B4],5:[hall(x) for x in B5]}
 logs={}
 for name,word in words.items():
  p=logseries(expword([(str(["m1","m2","m3"].index(g)),e) for g,e in word]))
  logs[name]={n:coords(homogeneous(p,n),bases[n],n) for n in (3,4,5)}
  assert all(not homogeneous(p,n) for n in (1,2))
 # Validate the published degree 3 and degree 4 data before extending.
 c3=json.loads((ROOT/"certificados/borromean_stage383_lyndon_hall_degree3.json").read_text())
 c4=json.loads((ROOT/"certificados/borromean_stage384_exponential_magnus_degree4.json").read_text())
 for name in ("R1","R2","R3"):
  assert encode(logs[name][3],B3)==c3["wirtinger_coordinates"][name]
 for name in ("r1","r2","r3"):
  assert encode(logs[name][3],B3)==c3["candidate_coordinates"][name]
 for name in ("R1","R2","R3","r1","r2","r3"):
  assert encode(logs[name][4],B4)==c4["degree_four_coordinates"][name]
 pairs=[("R1","r1"),("R2","r2"),("R3","r3")]
 diffs={}
 for a,b in pairs:
  inv=logs[b] # inverse word log equals negative log of original, but compute exactly from inverse word below
  iw=inverse_word(words[b])
  ip=logseries(expword([(str(["m1","m2","m3"].index(g)),e) for g,e in iw]))
  iv={n:coords(homogeneous(ip,n),bases[n],n) for n in (3,4,5)}
  diffs[a]=[logs[a][5][i]-iv[5][i] for i in range(48)]
 # Degree-five first-order conjugation directions:
 # [X_i,Q4_j] for all three W relators, and [H2,L3_k] for two independent L3 initials.
 def lift(v,n):
  p={}
  for coefficient,poly in zip(v,bases[n]):
   for monomial,value in poly.items():add(p,monomial,coefficient*value)
  return p
 q4=[lift(logs[name][4],4) for name in ("R1","R2","R3")]
 l3=[lift(logs[name][3],3) for name in ("R1","R2")]
 cols=[];labels=[]
 for j,Q4 in enumerate(q4,1):
  for i in range(3):
   cols.append(coords(bracket({str(i):Q(1)},Q4),bases[5],5));labels.append(f"[X{i+1},Q4_R{j}]")
 H2=[hall(x) for x in ("01","02","12")]
 for j,L in enumerate(l3,1):
  for hname,H in zip(("H01","H02","H12"),H2):
   cols.append(coords(bracket(H,L),bases[5],5));labels.append(f"[{hname},L{j}]")
 # Quadratic BCH terms: 1/2[A1,[A1,L3]]. Polarization gives
 # [Xi,[Xi,L]] on the diagonal and [Xi,[Xj,L]]+[Xj,[Xi,L]] off diagonal.
 for k,L in enumerate(l3,1):
  for i in range(3):
   for j in range(i,3):
    nested=bracket({str(i):Q(1)},bracket({str(j):Q(1)},L))
    if i!=j:
     nested2=bracket({str(j):Q(1)},bracket({str(i):Q(1)},L))
     for mon,val in nested2.items():add(nested,mon,val)
    cols.append(coords(nested,bases[5],5))
    labels.append(f"[X{i+1},[X{j+1},L{k}]]"+(f"+[X{j+1},[X{i+1},L{k}]]" if i!=j else ""))
 M=[[cols[j][i] for j in range(len(cols))] for i in range(48)]
 base=rank(M)
 individual={name:rank([row+[diffs[name][i]] for i,row in enumerate(M)]) for name in diffs}
 total=rank([row+[diffs[name][i] for name in ("R1","R2","R3")] for i,row in enumerate(M)])
 result={"stage":388,"method":"exponential Magnus logarithms through degree five; exact rational coordinates in standard Lyndon bases; rational BCH degree-five conjugation test","basis_dimensions":{"degree3":len(B3),"degree4":len(B4),"degree5":len(B5)},"degree5_lyndon_basis":B5,"degree3_and_degree4_reproduction_checks":True,"degree5_logarithm_coordinates":{name:encode(logs[name][5],B5) for name in words},"candidate_inverse_comparison_degree5":{name:encode(diffs[name],B5) for name in diffs},"linearized_degree5_direction_labels":labels,"nonlinear_bch_direction_count":len(cols),"nonlinear_bch_direction_rank":base,"individual_discrepancy_ranks_after_adjoining":individual,"rank_after_adjoining_all_three_discrepancies":total,"quotient_dimension_of_discrepancy_span":total-base,"interpretation":"The test compares degree-five discrepancies modulo the rational span of the degree-five BCH conjugation directions [X_i,Q4_Rj], [H2,L_j], and the polarized quadratic terms [X_i,[X_j,L_k]]+[X_j,[X_i,L_k]]. It includes the complete quadratic-in-degree-one part of exp(ad A)Q through degree five for each fixed relator.","limitations":"No conclusion about equality or inequality of normal closures or presented groups. The BCH space is still only a fixed-relator conjugation model. It does not include products of distinct conjugates, nonlinear syzygy corrections among relators, or all Andrews-Curtis/Nielsen transformations."}
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n")
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()


# Verify corrected degree-five implementation.
