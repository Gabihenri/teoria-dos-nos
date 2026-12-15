#!/usr/bin/env python3
"""Stage 450: exact peripheral normalization for boundary torus 2."""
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
 c329=load("borromean_stage329_explicit_wirtinger_isomorphism.json")
 c443=load("borromean_stage443_peripheral_commutator_identities.json")
 c445=load("borromean_stage445_common_marking_peripheral_audit.json")
 c447=load("borromean_stage447_homological_meridian_shear_audit.json")
 p=next(x for x in c445["results"] if int(x["boundary_component"])==2)
 assert p["matched_wirtinger_meridian"]=="m1"
 mu=[(g,int(s)) for g,s in p["meridian_word_common_marking"]]
 lb=[(g,int(s)) for g,s in p["longitude_word_common_marking"]]
 assert mu==[("m1",1)]
 R1=[(g,int(s)) for g,s in c329["target_presentation"]["relators"]["R1"]]
 R3=[(g,int(s)) for g,s in c329["target_presentation"]["relators"]["R3"]]
 x=next(z for z in c443["results"] if int(z["component"])==1)
 lam=[(g,int(s)) for g,s in x["longitude_preferred"]]
 assert lam==[("m3",-1),("m2",1),("m3",1),("m2",-1)]
 # A short, explicit conjugator gives the entire discrepancy as one R3-cell.
 q=[("m2",1),("m3",-1),("m2",-1),("m3",1),("m2",1),("m1",-1),("m3",-1)]
 discrepancy=cat(lb,lam)
 assert discrepancy==cat(q,inv(R3),inv(q))
 # Therefore longitude_based = q R3^-1 q^-1 lambda_1^-1,
 # and equals lambda_1^-1 in the presented group.
 assert lb==cat(q,inv(R3),inv(q),inv(lam))
 # R1 is [lambda_1^-1,m1], so it gives the commutation relation.
 assert R1==cat(inv(lam),[("m1",1)],lam,[("m1",-1)])
 # Full based commutator has an explicit three-cell normal-closure witness.
 comm=cat(mu,lb,inv(mu),inv(lb))
 witness=cat(cat(mu,q),inv(R3),inv(cat(mu,q)),inv(R1),cat(q,R3,inv(q)))
 assert comm==witness
 payload={
  "stage":450,
  "status":"verified_simultaneous_peripheral_pair_normalization_boundary_2",
  "boundary_component":2,
  "matched_wirtinger_component":1,
  "fixed_global_marking":c445["fixed_marking"],
  "based_meridian":ser(mu),
  "based_longitude":ser(lb),
  "preferred_longitude_target":ser(lam),
  "longitude_discrepancy_conjugator_q":ser(q),
  "normalization":{
   "exact_free_group_identity":"lambda_based * lambda_1 = q * R3^-1 * q^-1",
   "longitude_equals_preferred_inverse_modulo_R3":True,
   "based_meridian_equals_m1_exactly":True,
   "simultaneous_pair_identification":"(mu_based,lambda_based) = (m1,lambda_1^-1) in the presented group",
   "longitude_based_equals_q_R3_inverse_q_inverse_lambda1_inverse":True
  },
  "normal_closure_certificate":{
   "defining_relators":["R1","R3"],
   "R1_identity":"R1 = lambda_1^-1 * m1 * lambda_1 * m1^-1",
   "longitude_difference_identity":"lambda_based * lambda_1 = q * R3^-1 * q^-1",
   "based_commutator_identity":"[m1,lambda_based] = (m1*q) * R3^-1 * (m1*q)^-1 * R1^-1 * q * R3 * q^-1",
   "relator_cells":3,
   "conjugators":{
    "first_R3_inverse":"m1*q",
    "R1_inverse":"identity",
    "final_R3":"q"
   }
  },
  "checks":{
   "based_meridian_is_m1_in_free_group":True,
   "longitude_discrepancy_is_one_conjugate_of_R3_inverse":True,
   "longitude_matches_inverse_preferred_modulo_R3":True,
   "r1_reconstructed_exactly":True,
   "r3_reconstructed_exactly":True,
   "based_commutator_has_explicit_three_cell_witness":True,
   "peripheral_pair_identification_verified":True
  },
  "interpretation":"Boundary torus 2 has based meridian exactly m1. Its based longitude differs from lambda_1^-1 by the single conjugate q*R3^-1*q^-1. Thus the peripheral pair is identified with (m1,lambda_1^-1) in the presented group. The based commutator has an explicit normal-closure certificate using two R3-cells and one R1-cell.",
  "limitations":[
   "The result is an algebraic identification under the fixed global marking; it does not construct an ambient isotopy or an explicit homeomorphism from the triangulated exterior to the diagram.",
   "The longitude sign is inverse to the preferred Wirtinger longitude under the current boundary orientation convention.",
   "No new geometric path between the diagrammatic and semisimplicial basepoints is constructed."
  ],
  "source_certificates":{
   "stage329":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
   "stage443":"certificados/borromean_stage443_peripheral_commutator_identities.json",
   "stage445":"certificados/borromean_stage445_common_marking_peripheral_audit.json",
   "stage447":"certificados/borromean_stage447_homological_meridian_shear_audit.json"
  },
  "verifier":"scripts/borromean_stage450_simultaneous_peripheral_normalization_boundary2.py"
 }
 out=ROOT/"certificados/borromean_stage450_simultaneous_peripheral_normalization_boundary2.json"
 out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print("Boundary 2 based meridian = m1 — PASS")
 print("Longitude discrepancy = q * R3^-1 * q^-1 — PASS")
 print("Based longitude = lambda_1^-1 modulo R3 — PASS")
 print("Based commutator has explicit 3-cell R1/R3 witness — PASS")
 print("Stage 450: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__": main()
