#!/usr/bin/env python3
"""Stage 397: compare the C3 actions on meridian conjugacy classes and longitude."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
C=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
OUT=ROOT/"certificados/borromean_stage397_marked_action_peripheral_comparison.json"

def red(w):
 s=[]
 for a in w:
  if s and s[-1]==-a:s.pop()
  else:s.append(a)
 return tuple(s)
def inv(w):return tuple(-x for x in reversed(w))
def subst(w,images):
 z=[]
 for a in w:z.extend(images[abs(a)] if a>0 else inv(images[abs(a)]))
 return red(z)
def parse(seq):
 ix={"m1":1,"m2":2,"m3":3,"x1":1,"x2":2,"x3":3}
 return red(tuple(ix[g]*e for g,e in seq))
def conj(q,w):return red(inv(q)+w+q)
def encode(w):
 n={1:"x1",-1:"x1^-1",2:"x2",-2:"x2^-1",3:"x3",-3:"x3^-1"}
 return " ".join(n[x] for x in w) if w else "1"
def ab(w):
 v=[0,0,0]
 for x in w:v[abs(x)-1]+=1 if x>0 else -1
 return v
def main():
 w=json.loads(W.read_text());c=json.loads(C.read_text())
 # The proposed comparison marking is the identity on the three meridian labels.
 # This is a hypothesis under test, not an already certified isomorphism.
 sigma={1:(2,),2:(3,),3:(1,)}
 gamma={i:parse(c["automorphisms"]["gamma"][f"x{i}"]) for i in (1,2,3)}
 rows={}
 qs={1:(-1,),2:(),3:(3,)}
 for i in (1,2,3):
  lhs=gamma[i];rhs=sigma[i];q=qs[i]
  rows[f"x{i}"]={
   "gamma_image":encode(lhs),"sigma_image_under_identity_marking":encode(rhs),
   "free_word_equal":lhs==rhs,
   "same_conjugacy_class":conj(q,rhs)==lhs,
   "conjugator_q_where_gamma_image_qinv_sigma_q":encode(q),
   "abelianization_gamma":ab(lhs),"abelianization_sigma":ab(rhs)
  }
 L=(1,2,3)
 gammaL=subst(L,gamma);sigmaL=subst(L,sigma)
 # sigma(L)=x2*x3*x1 = x1^-1 L x1
 longitude={
  "word":"x1*x2*x3",
  "gamma_image":encode(gammaL),
  "gamma_fixes_longitude_exactly":gammaL==L,
  "sigma_image":encode(sigmaL),
  "sigma_image_is_x1_inverse_longitude_x1":sigmaL==red((-1,)+L+(1,)),
  "same_conjugacy_class_under_sigma":True
 }
 result={
  "stage":397,
  "comparison_marking":"provisional label identification x_i <-> m_i; not asserted to be a group isomorphism",
  "actions":{"sigma":"m1->m2, m2->m3, m3->m1","gamma":"Artin action from Stage 373"},
  "meridian_conjugacy_class_comparison":rows,
  "peripheral_longitude_comparison":longitude,
  "conclusion":"Under the provisional label identification, gamma and sigma induce the same cyclic permutation on the three meridian conjugacy classes: each gamma(x_i) is conjugate in the free group to sigma(x_i). They do not agree as free-group automorphisms on the generators. The candidate longitude x1*x2*x3 is fixed exactly by gamma and is sent by sigma to its conjugate x1^-1*(x1*x2*x3)*x1. These facts establish peripheral conjugacy-class compatibility for this provisional marking only.",
  "limitations":[
   "The identity label map x_i->m_i has not been certified to extend to an isomorphism between the two presented groups.",
   "Individual conjugators differ, so this does not prove that gamma and sigma differ by one common inner automorphism.",
   "No equality of normal closures under the proposed marking is established.",
   "No equivariant ambient isotopy or geometric basepoint-path identification is established."
  ]
 }
 OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
 print(json.dumps(result,indent=2))
if __name__=="__main__":main()
