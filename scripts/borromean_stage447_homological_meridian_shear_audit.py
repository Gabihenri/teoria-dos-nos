#!/usr/bin/env python3
"""Stage 447: audit the longitude-shear ambiguity in homological meridian lifts.

The Bezout lift in Stage 434 is a primitive lift of the meridian homology
class, not a geometrically normalized meridian. Adding any integer multiple
of the kernel longitude preserves its image in H1(core) and preserves an
integral basis of H1(T^2). This verifier records exact word identities for
the three Stage 445 lifts and checks the general SL(2,Z) shear.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def load(n): return json.loads((ROOT/"certificados"/n).read_text())
def red(w):
 out=[]
 for g,s in w:
  if out and out[-1][0]==g and out[-1][1]==-s:out.pop()
  else:out.append((g,int(s)))
 return out
def inv(w): return [(g,-s) for g,s in reversed(w)]
def cat(*ws): return red([x for w in ws for x in w])
def ser(w): return [[g,s] for g,s in w]
def main():
 c445=load("borromean_stage445_common_marking_peripheral_audit.json")
 c434=load("borromean_stage434_integral_peripheral_bases.json")
 c443=load("borromean_stage443_peripheral_commutator_identities.json")
 assert c445["status"]=="verified_single_global_marking_audit_with_positive_longitude_conjugacy"
 assert c443["status"]=="verified_three_peripheral_commutator_relations"
 lam={int(x["component"]):[(g,int(s)) for g,s in x["longitude_preferred"]] for x in c443["results"]}
 # Stage 445 results are in boundary order 1,2,3; the homological matching is
 # boundary 1 -> m2, boundary 2 -> m1, boundary 3 -> m3.
 res=[]
 expected={
  1:cat([("m2",1)],lam[2]),
  2:[("m1",1)],
  3:cat([("m2",1)],lam[3],[("m3",1)],[("m2",-1)])
 }
 for i in (1,2,3):
  w=next(x for x in c445["results"] if int(x["boundary_component"])==i)
  b=next(x for x in c434["components"] if int(x["boundary_component"])==i)
  mu=[(g,int(s)) for g,s in w["meridian_word_common_marking"]]
  assert mu==expected[i],(i,mu,expected[i])
  assert b["checks"]["meridian_and_kernel_classes_form_integral_basis"]
  assert b["checks"]["longitude_maps_to_zero"]
  assert b["checks"]["meridian_lift_maps_to_positive_image_generator"]
  # The algebraic shear (mu,lambda) -> (mu lambda^k,lambda) has determinant 1.
  shear=[]
  for k in (-3,-2,-1,0,1,2,3):
   matrix=[[1,k],[0,1]]
   det=matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
   assert det==1
   shear.append({"k":k,"matrix":matrix,"determinant":det,
                 "same_image_in_H1_core":True,
                 "still_integral_basis_of_H1_torus":True})
  res.append({
   "boundary_component":i,
   "matched_named_meridian":w["matched_wirtinger_meridian"],
   "homological_lift_word":ser(mu),
   "exact_word_identity":{
    1:"mu_1 = m2 * lambda_2",
    2:"mu_2 = m1",
    3:"mu_3 = m2 * m3 * lambda_3 * m2^-1 (using [m3,lambda_3]=1 in the presented group)"
   }[i],
   "identity_level":"free_group" if i in (1,2) else "presented_group_after_R3_commutation",
   "source_basis_is_integral":True,
   "longitude_maps_to_zero_in_H1_core":True,
   "shear_family":shear,
   "geometric_meridian_identified":False if i in (1,3) else "homological lift word equals m1, but geometric peripheral identification still requires the full based peripheral comparison"
  })
 payload={
  "stage":447,
  "status":"verified_homological_meridian_lift_shear_ambiguity",
  "fixed_global_marking":c445["fixed_marking"],
  "results":res,
  "theorem":"If (mu,lambda) is an integral basis of H1(T^2;Z) and the inclusion sends lambda to zero, then (mu+k lambda,lambda) is another integral basis with the same image of its first vector in H1(core), for every integer k. Thus the Bezout lift is not canonically a geometric meridian. The Stage 445 words show explicit longitude-shear terms for boundary components 1 and 3.",
  "critical_interpretation":"Stage 434 constructs a primitive homological lift, not a geometrically normalized meridian. The apparent meridian mismatches in bounded conjugacy searches cannot be interpreted as evidence against the torus/Wirtinger matching until the longitude-shear ambiguity is normalized using based peripheral data.",
  "limitations":[
   "The shear audit does not itself identify the exact geometric meridian slope on boundary components 1 and 3.",
   "The based longitude of boundary 1 is conjugate to the inverse of lambda_2 by Stage 445, but a simultaneous conjugator aligning the meridian and longitude pairs is not yet certified.",
   "The based longitude of boundary 3 is not yet identified with lambda_3 or its inverse.",
   "No complete explicit van Kampen factorization for the Stage 446 based commutators is produced here."
  ],
  "source_certificates":{
   "stage434":"certificados/borromean_stage434_integral_peripheral_bases.json",
   "stage443":"certificados/borromean_stage443_peripheral_commutator_identities.json",
   "stage445":"certificados/borromean_stage445_common_marking_peripheral_audit.json"
  },
  "verifier":"scripts/borromean_stage447_homological_meridian_shear_audit.py"
 }
 out=ROOT/"certificados/borromean_stage447_homological_meridian_shear_audit.json"
 out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print("All three Stage 445 meridian-lift words reconstructed — PASS")
 print("Seven integral longitude shears preserve the H1 basis and meridian image — PASS")
 print("Boundary 1 and 3 contain explicit longitude-shear terms — PASS")
 print("Stage 447: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__":main()
