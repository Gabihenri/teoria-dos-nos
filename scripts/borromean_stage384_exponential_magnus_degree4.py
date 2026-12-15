#!/usr/bin/env python3
"""Stage 384: degree-four exponential-Magnus comparison in a Lyndon basis."""
import json
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W_FILE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C_FILE=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
CERT_FILE=ROOT/"certificados/borromean_stage384_exponential_magnus_degree4.json"
ALPHABET="012"; GENERATORS=["m1","m2","m3"]
MATCHES={"R1":"r1","R2":"r2","R3":"r3"}
LYNDON4=["0001","0002","0011","0012","0021","0022","0102","0111","0112","0121","0122","0211","0212","0221","0222","1112","1122","1222"]
EXPECTED3={"R1":{"012":1},"R2":{"021":1},"R3":{"012":-1,"021":-1}}
EXPECTED3C={"r1":{"012":-1},"r2":{"021":-1},"r3":{"012":1,"021":1}}
def add(o,k,v):
 o[k]=o.get(k,Fraction(0))+v
 if o[k]==0: del o[k]
def mul(a,b):
 o={}
 for x,c in a.items():
  for y,d in b.items():
   if len(x+y)<=4:add(o,x+y,c*d)
 return o
def expfactor(letter,e):
 return {"":Fraction(1),**{letter*n:Fraction(e**n,factorial(n)) for n in range(1,5)}}
def expand(word):
 p={"":Fraction(1)}
 for g,e in word:
  if e not in (-1,1):raise ValueError("exponents must be +/-1")
  p=mul(p,expfactor(str(GENERATORS.index(g)),e))
 return p
def hom(p,n):return {w:c for w,c in sorted(p.items()) if len(w)==n}
def lyndon(w):return all(w<w[i:] for i in range(1,len(w)))
def bracket(a,b):
 o={}
 for x,c in a.items():
  for y,d in b.items():
   add(o,x+y,c*d);add(o,y+x,-c*d)
 return o
def hall(w):
 if len(w)==1:return {w:Fraction(1)}
 i=next(i for i in range(1,len(w)) if lyndon(w[i:]))
 return bracket(hall(w[:i]),hall(w[i:]))
def coords(target,basis,n):
 mons=["".join(x) for x in product(ALPHABET,repeat=n)]
 A=[[Fraction(basis[j].get(m,0)) for j in range(len(basis))]+[Fraction(target.get(m,0))] for m in mons]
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
 out=[Fraction(0) for _ in basis]
 for i,j in enumerate(piv):out[j]=A[i][-1]
 return out
def sparse(v,words):
 return {words[i]:(int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}") for i,x in enumerate(v) if x}
def det3(a,b,c):
 return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def main():
 w=json.loads(W_FILE.read_text());c=json.loads(C_FILE.read_text())
 wr=w["target_presentation"]["relators"]
 cr={n:[[g.replace("x","m"),e] for g,e in v] for n,v in c["borromean_filling"]["closure_relators"].items()}
 words3=["001","002","011","012","021","022","112","122"]
 b3=[hall(x) for x in words3];b4=[hall(x) for x in LYNDON4]
 assert len(LYNDON4)==18 and all(lyndon(x) for x in LYNDON4)
 expansions={}
 for n,v in {**wr,**cr}.items():
  p=expand(v);assert not hom(p,1) and not hom(p,2)
  expansions[n]={"degree3":sparse(coords(hom(p,3),b3,3),words3),"degree4":sparse(coords(hom(p,4),b4,4),LYNDON4)}
 assert {k:v["degree3"] for k,v in expansions.items() if k.startswith("R")}==EXPECTED3
 assert {k:v["degree3"] for k,v in expansions.items() if k.startswith("r")}==EXPECTED3C
 comparisons={};rows=[]
 for a,b in MATCHES.items():
  av=[Fraction(expansions[a]["degree4"].get(x,0)) for x in LYNDON4]
  bv=[Fraction(expansions[b]["degree4"].get(x,0)) for x in LYNDON4]
  diff=[x+y for x,y in zip(av,bv)];rows.append(diff);assert any(diff)
  comparisons[a+" vs "+b+"^-1"]={"degree3_classes_match_after_inversion":True,"wirtinger_degree4":sparse(av,LYNDON4),"candidate_degree4":sparse(bv,LYNDON4),"degree4_difference_R_minus_log_inverse_candidate":sparse(diff,LYNDON4),"difference_nonzero":True}
 expected=[{"0021":"-1","0112":"1"},{"0212":"-1","0221":"-1"},{"0112":"1","0212":"3","0221":"2"}]
 actual=[sparse(r,LYNDON4) for r in rows];assert actual==expected
 assert all(x.denominator==1 for r in rows for x in r)
 minors=[abs(det3(*[[r[j] for j in cols] for r in rows])) for cols in combinations(range(18),3)]
 divisor=0
 for x in minors:divisor=gcd(divisor,x)
 assert divisor==1 and any(minors)
 result={"stage":384,"method":"exponential Magnus (Malcev) expansion m_i -> exp(X_i), followed by exact coordinates in the standard Lyndon basis of the degree-four free Lie algebra","truncation_degree":4,"generator_order":GENERATORS,"basis_lyndon_words_degree4":LYNDON4,"basis_dimension":18,"all_six_relators_have_zero_degree_one_and_two_terms":True,"degree_three_coordinates_reproduced_from_stage383":True,"relator_correspondence":MATCHES,"degree_four_coordinates":{k:v["degree4"] for k,v in expansions.items()},"comparisons_after_inverting_candidate_relators":comparisons,"difference_rows":actual,"difference_lattice":{"rank_over_Q":3,"integer_coordinates":True,"gcd_of_maximal_minors":divisor,"smith_invariant_factors":[1,1,1],"primitive":True},"conclusion":"After aligning the degree-three classes by replacing each candidate relator r_i with r_i^{-1}, the degree-four logarithmic coordinates differ nontrivially for all three corresponding pairs. The three difference vectors are independent and generate a primitive rank-three sublattice in the degree-four Lyndon lattice.","limitations":"The degree-four discrepancy concerns these specific words under the fixed exponential Magnus expansion and fixed generator identification. It does not rule out conjugations, Nielsen or Andrews-Curtis transformations, equality of normal closures, isomorphism of the presented groups, or peripheral equivalence."}
 assert json.loads(CERT_FILE.read_text())==result
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
