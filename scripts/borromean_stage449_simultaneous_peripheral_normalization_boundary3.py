#!/usr/bin/env python3
"""Stage 449: simultaneous peripheral normalization for boundary torus 3."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(n): return json.loads((ROOT/"certificados"/n).read_text())
def red(w):
 out=[]
 for g,s0 in w:
  s=int(s0)
  if out and out[-1][0]==g and out[-1][1]==-s: out.pop()
  else: out.append((g,s))
 return out
def inv(w): return red([(g,-s) for g,s in reversed(w)])
def cat(*ws): return red([x for w in ws for x in w])
def ser(w): return [[g,s] for g,s in w]
def main():
 c443=load("borromean_stage443_peripheral_commutator_identities.json")
 c445=load("borromean_stage445_common_marking_peripheral_audit.json")
 c447=load("borromean_stage447_homological_meridian_shear_audit.json")
 c329=load("borromean_stage329_explicit_wirtinger_isomorphism.json")
 p=next(x for x in c445["results"] if int(x["boundary_component"])==3)
 assert p["matched_wirtinger_meridian"]=="m3"
 mu=[(g,int(s)) for g,s in p["meridian_word_common_marking"]]
 lam_b=[(g,int(s)) for g,s in p["longitude_word_common_marking"]]
 q=[("m2",1),("m3",-1),("m1",1),("m2",-1),("m1",-1),("m2",1),("m3",-1)]
 x=next(z for z in c443["results"] if int(z["component"])==3)
 lam=[(g,int(s)) for g,s in x["longitude_preferred"]]
 m3=[("m3",1)]
 r3=[(g,int(s)) for g,s in c329["target_presentation"]["relators"]["R3"]]
 # The based longitude is simultaneously conjugate to inverse preferred longitude.
 assert lam_b==cat(q,inv(lam),inv(q))
 # Stage 447's Bezout lift has one positive longitude shear.
 assert mu==cat([("m1",1),("m2",1),("m1",-1),("m3",1),("m2",-1)])
 # Multiplication by the based longitude removes that shear.
 mu_norm=cat(mu,lam_b)
 q_m3_qinv=cat(q,m3,inv(q))
 assert mu_norm==q_m3_qinv
 # The defining relator is exactly lambda_3^-1*m3*lambda_3*m3^-1.
 r3_rebuilt=cat(inv(lam),m3,lam,inv(m3))
 assert r3==r3_rebuilt
 # Based commutator [mu,lambda_b] is q*R3^-1*q^-1.
 based_comm=cat(mu,lam_b,inv(mu),inv(lam_b))
 comm_witness=cat(q,inv(r3),inv(q))
 assert based_comm==comm_witness
 # The normalized pair is a simultaneous conjugate of (m3,lambda_3^-1).
 assert mu_norm==cat(q,m3,inv(q))
 assert lam_b==cat(q,inv(lam),inv(q))
 payload={
  "stage":449,
  "status":"verified_simultaneous_peripheral_pair_normalization_boundary_3",
  "boundary_component":3,
  "matched_wirtinger_component":3,
  "fixed_global_marking":c445["fixed_marking"],
  "based_meridian_lift":ser(mu),
  "based_longitude":ser(lam_b),
  "preferred_longitude_target":ser(lam),
  "simultaneous_conjugator_q":ser(q),
  "normalization":{
   "formula":"mu_normalized = mu_based * lambda_based",
   "normalized_meridian_word":ser(mu_norm),
   "normalized_longitude_word":ser(lam_b),
   "normalized_meridian_equals_q_m3_q_inverse":True,
   "based_longitude_equals_q_lambda3_inverse_q_inverse":True,
   "both_pair_entries_simultaneously_conjugated_by_q":True
  },
  "normal_closure_certificate":{
   "defining_relator":"R3",
   "exact_identity":"R3 = lambda_3^-1 * m3 * lambda_3 * m3^-1",
   "based_commutator_identity":"[mu_based,lambda_based] = q * R3^-1 * q^-1",
   "based_commutator_witness_conjugator":"q",
   "number_of_defining_relator_cells":1
  },
  "checks":{
   "based_longitude_is_q_lambda3_inverse_q_inverse_in_free_group":True,
   "longitude_shear_correction_verified_in_free_group":True,
   "normalized_meridian_is_q_m3_q_inverse_in_free_group":True,
   "r3_reconstructed_exactly":True,
   "simultaneous_pair_conjugacy_verified":True,
   "based_commutator_is_conjugate_of_R3_inverse":True
  },
  "interpretation":"For boundary torus 3 (homologically matched to Wirtinger component 3), the based longitude is q*lambda_3^-1*q^-1. Multiplying the Stage 447 homological meridian lift by the based longitude removes the +longitude shear, yielding q*m3*q^-1. Thus the complete based peripheral pair is simultaneously conjugate to (m3,lambda_3^-1). Its commutator is exactly q*R3^-1*q^-1, a one-cell normal-closure certificate.",
  "limitations":[
   "The simultaneous normalization for boundary component 2 remains unresolved.",
   "The result is an algebraic peripheral identification in the presented group; it does not construct an ambient isotopy or a homeomorphism from the triangulated exterior to the diagrammatic exterior.",
   "The longitude orientation is the inverse of the preferred Wirtinger longitude under the current boundary orientation convention."
  ],
  "source_certificates":{
   "stage329":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
   "stage443":"certificados/borromean_stage443_peripheral_commutator_identities.json",
   "stage445":"certificados/borromean_stage445_common_marking_peripheral_audit.json",
   "stage447":"certificados/borromean_stage447_homological_meridian_shear_audit.json"
  },
  "verifier":"scripts/borromean_stage449_simultaneous_peripheral_normalization_boundary3.py"
 }
 out=ROOT/"certificados/borromean_stage449_simultaneous_peripheral_normalization_boundary3.json"
 out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print("Boundary 3 based longitude = q * lambda3^-1 * q^-1 — PASS")
 print("Longitude shear correction gives q * m3 * q^-1 — PASS")
 print("Both peripheral generators simultaneously conjugated by q — PASS")
 print("Based commutator is q * R3^-1 * q^-1 — PASS")
 print("Stage 449: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__": main()
