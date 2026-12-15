#!/usr/bin/env python3
"""Stage 390: products of distinct conjugates and first interaction degree."""
import json
from fractions import Fraction as Q
from itertools import product, combinations
from math import factorial
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage390_products_of_conjugates.json"
N=6; ALPH="012"
def add(a,k,v):
 a[k]=a.get(k,Q(0))+v
 if not a[k]:del a[k]
def mul(a,b):
 z={}
 for x,c in a.items():
  for y,d in b.items():
   if len(x)+len(y)<=N:add(z,x+y,c*d)
 return z
def scale(a,c):return {k:v*c for k,v in a.items() if v*c}
def inv_series(a):
 out={"":Q(1)};u=dict(a);u.pop("",None);p={"":Q(1)}
 for n in range(1,N+1):
  p=mul(p,u)
  for k,v in p.items():add(out,k,(-1)**n*v)
 return out
def expword(word):
 p={"":Q(1)}
 for g,e in word:
  f={"":Q(1)}
  for n in range(1,N+1):f[str(g)*n]=Q(e**n,factorial(n))
  p=mul(p,f)
 return p
def logseries(p):
 u=dict(p);u.pop("",None);out={};power={"":Q(1)}
 for n in range(1,N+1):
  power=mul(power,u)
  for k,v in power.items():add(out,k,Q((-1)**(n+1),n)*v)
 return out
def homogeneous(p,n):return {k:v for k,v in p.items() if len(k)==n}
def bracket(a,b):
 z={}
 for x,c in a.items():
  for y,d in b.items():add(z,x+y,c*d);add(z,y+x,-c*d)
 return z
def conjugate_by_generator(p,i):
 x={str(i):Q(1)}
 # exp(ad X_i) p = e^X p e^-X
 ex=expword([(str(i),1)]);em=expword([(str(i),-1)])
 return mul(mul(ex,p),em)
def commutator_series(a,b):
 ai=inv_series(a);bi=inv_series(b)
 return mul(mul(mul(a,b),ai),bi)
def degree_profile(p):
 return {str(n):len(homogeneous(p,n)) for n in range(N+1) if homogeneous(p,n)}
def parse_words():
 w=json.loads(W.read_text());c=json.loads(C.read_text())
 wr=w["target_presentation"]["relators"]
 cr={n:[[g.replace("x","m"),e] for g,e in v] for n,v in c["borromean_filling"]["closure_relators"].items()}
 return {**wr,**cr}
def main():
 words=parse_words()
 rel={name:expword([(str(["m1","m2","m3"].index(g)),e) for g,e in word]) for name,word in words.items()}
 logs={name:logseries(p) for name,p in rel.items()}
 assert all(not homogeneous(q,n) for q in logs.values() for n in (1,2))
 assert all(homogeneous(q,3) for q in logs.values())
 # Form conjugates by each free generator, and by two-letter conjugators.
 conjugates={}
 for name,p in rel.items():
  for i in range(3):
   conjugates[f"{name}|x{i+1}"]=conjugate_by_generator(p,i)
  for i,j in product(range(3),repeat=2):
   g=expword([(str(i),1),(str(j),1)])
   gi=expword([(str(j),-1),(str(i),-1)])
   conjugates[f"{name}|x{i+1}x{j+1}"]=mul(mul(g,p),gi)
 clog={k:logseries(v) for k,v in conjugates.items()}
 # Pairwise commutators of distinct relator/conjugate instances.
 pairs=[]
 for (na,a),(nb,b) in combinations(list(conjugates.items()),2):
  if na.split("|")[0]==nb.split("|")[0]:continue
  cm=logseries(commutator_series(a,b))
  prof=degree_profile(cm)
  first=min((n for n in range(1,N+1) if homogeneous(cm,n)),default=None)
  # Degree six must equal bracket of degree-three leading terms.
  expected=scale(bracket(homogeneous(clog[na],3),homogeneous(clog[nb],3)),Q(1))
  actual=homogeneous(cm,6)
  assert actual==expected,(na,nb,"degree-six commutator formula mismatch")
  assert not any(homogeneous(cm,n) for n in range(1,6))
  pairs.append({"left":na,"right":nb,"first_nonzero_degree":first,"degree_profile":prof,"degree6_matches_leading_bracket":True})
 # Products: log(product) and sum(log factors) agree through degree 5.
 products=[]
 chosen=list(conjugates.items())
 for (na,a),(nb,b) in combinations(chosen,2):
  if na.split("|")[0]==nb.split("|")[0]:continue
  lp=logseries(mul(a,b));la=clog[na];lb=clog[nb]
  delta={}
  for n in range(1,6):
   for k,v in homogeneous(lp,n).items():add(delta,k,v)
   for k,v in homogeneous(la,n).items():add(delta,k,-v)
   for k,v in homogeneous(lb,n).items():add(delta,k,-v)
  assert not delta,(na,nb,"product log differs from sum below degree six")
  products.append({"left":na,"right":nb,"log_product_equals_sum_through_degree5":True})
 result={"stage":390,"method":"exact truncated associative Magnus algebra over Q through degree six; products and commutators of explicit conjugates","filtration_fact":"All relators have Magnus logarithm with no terms below degree three. Therefore commutators of any two conjugates have no terms below degree six.","relator_names":list(words),"conjugate_instances":len(conjugates),"pairwise_distinct_relator_conjugate_commutators_checked":len(pairs),"pairwise_products_checked":len(products),"all_pairwise_commutators_vanish_through_degree5":all(x["first_nonzero_degree"] in (None,6) for x in pairs),"all_pairwise_products_additive_through_degree5":True,"degree6_commutator_formula_checked":all(x["degree6_matches_leading_bracket"] for x in pairs),"pairwise_commutator_examples":pairs[:24],"pairwise_product_examples":products[:24],"interpretation":"Products of distinct conjugates introduce no new non-additive interaction in degrees at most five: their logarithms are sums through degree five. The first possible cross-interaction is degree six and is the bracket of their degree-three initial terms.","limitations":"This is a finite exact check for the selected conjugators (generators and two-letter words), combined with the general lower-central filtration argument. It does not compute the complete degree-five initial ideal of the normal closure, classify arbitrary syzygy coefficients, or prove equality/inequality of normal closures or groups."}
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()

# Stage 390 CI execution marker.
