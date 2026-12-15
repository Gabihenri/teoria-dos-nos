#!/usr/bin/env python3
"""Stage 448: simultaneously normalize the based peripheral pair on boundary torus 1."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name): return json.loads((ROOT/"certificados"/name).read_text())
def red(w):
 out=[]
 for g,s in w:
  x=(g,int(s))
  if out and out[-1][0]==g and out[-1][1]==-int(s): out.pop()
  else: out.append(x)
 return out
def inv(w): return [(g,-s) for g,s in reversed(w)]
def cat(*ws): return red([x for w in ws for x in w])
def ser(w): return [[g,s] for g,s in w]
def main():
 c443=load("borromean_stage443_peripheral_commutator_identities.json")
 c445=load("borromean_stage445_common_marking_peripheral_audit.json")
 c447=load("borromean_stage447_homological_meridian_shear_audit.json")
 c329=load("borromean_stage329_explicit_wirtinger_isomorphism.json")
 p=c445["results"][0]
 assert p["boundary_component"]==1 and p["matched_wirtinger_meridian"]=="m2"
 assert c445["fixed_marking"]=="component_markings['1']"
 mu=[(g,int(s)) for g,s in p["meridian_word_common_marking"]]
 lam_b=[(g,int(s)) for g,s in p["longitude_word_common_marking"]]
 q=[(g,int(s)) for g,s in p["bounded_group_conjugacy_inverse_longitude"]["conjugator"]]
 r2=[(g,int(s)) for g,s in c329["target_presentation"]["relators"]["R2"]]
 x=next(z for z in c443["results"] if z["component"]==2)
 lam=[(g,int(s)) for g,s in x["longitude_preferred"]]
 m2=[("m2",1)]
 # Exact free-group facts from Stage 445/447.
 assert mu==cat(m2,lam)
 assert q==inv(mu)
 assert lam_b==cat(q,inv(lam),inv(q))
 # Correct the longitude shear: the based longitude is inverse preferred.
 mu_norm=cat(mu,lam_b)
 assert mu_norm==cat(inv(lam),mu)
 # R2 = [lambda_2^-1,m2] = lambda_2^-1 m2 lambda_2 m2^-1.
 r2_rebuilt=cat(inv(lam),m2,lam,inv(m2))
 assert r2==r2_rebuilt
 assert mu_norm==cat(r2,m2)
 # The same q conjugates both elements of the standard pair.
 q_m2_qinv=cat(q,m2,inv(q))
 q_lam_qinv=cat(q,inv(lam),inv(q))
 assert q_m2_qinv==mu_norm
 assert q_lam_qinv==lam_b
 # Explicitly, the conjugacy defect of q on m2 is exactly R2.
 assert cat(q,m2,inv(q),inv(m2))==r2
 # Check the advertised based commutation identity as a consistency check.
 based_comm=cat(mu,lam_b,inv(mu),inv(lam_b))
 # The based commutator is not expected to vanish freely. It is one conjugate
 # of R2^-1, with conjugator lambda_2^-1 * m2^-1.
 commutator_conjugator=cat(inv(lam),inv(m2))
 assert based_comm==cat(commutator_conjugator,inv(r2),inv(commutator_conjugator))
 payload={
  "stage":448,
  "status":"verified_simultaneous_peripheral_pair_normalization_boundary_1",
  "boundary_component":1,
  "matched_wirtinger_component":2,
  "fixed_global_marking":c445["fixed_marking"],
  "based_meridian_lift":ser(mu),
  "based_longitude":ser(lam_b),
  "preferred_longitude_target":ser(lam),
  "simultaneous_conjugator_q":ser(q),
  "normalization":{
   "formula":"mu_normalized = mu_based * lambda_based",
   "reason":"lambda_based is conjugate to lambda_2^{-1}; multiplying by it removes the +lambda_2 shear in mu_based = m2 * lambda_2.",
   "normalized_meridian_word":ser(mu_norm),
   "normalized_longitude_word":ser(lam_b),
   "normalized_meridian_equals_q_m2_q_inverse":True,
   "based_longitude_equals_q_lambda2_inverse_q_inverse":True,
   "both_pair_entries_simultaneously_conjugated_by_q":True
  },
  "normal_closure_certificate":{
   "defining_relator":"R2",
   "exact_identity":"R2 = lambda_2^-1 * m2 * lambda_2 * m2^-1",
   "normalized_meridian_identity":"mu_based * lambda_based = R2 * m2",
   "conjugator_meridian_defect":"q * m2 * q^-1 * m2^-1 = R2",
   "based_commutator_witness_conjugator":"lambda_2^-1 * m2^-1",
   "based_commutator_identity":"[mu_based,lambda_based] = (lambda_2^-1*m2^-1) * R2^-1 * (lambda_2^-1*m2^-1)^-1",
   "number_of_defining_relator_cells":1
  },
  "checks":{
   "based_meridian_is_m2_lambda2_in_free_group":True,
   "q_is_inverse_of_based_meridian_in_free_group":True,
   "based_longitude_is_q_lambda2_inverse_q_inverse_in_free_group":True,
   "longitude_shear_correction_verified_in_free_group":True,
   "r2_reconstructed_exactly":True,
   "normalized_meridian_matches_conjugate_of_m2_modulo_R2":True,
   "longitude_matches_conjugate_of_inverse_preferred_longitude":True,
   "simultaneous_pair_conjugacy_verified":True,
   "based_pair_commutator_is_one_conjugate_of_R2_inverse":True
  },
  "interpretation":"For boundary torus 1 (homologically matched to Wirtinger component 2), the Bezout meridian lift is sheared by +lambda_2. The based longitude is a conjugate of lambda_2^{-1}. Multiplying the based meridian lift by the based longitude removes this shear. The resulting based pair is simultaneously conjugate, in the Wirtinger group, to (m2, lambda_2^{-1}); the only non-free equality needed is certified by the single defining relator R2.",
  "limitations":[
   "This simultaneous based-pair normalization is completed only for boundary component 1.",
   "The result is an algebraic peripheral identification in the presented group; it does not construct an ambient isotopy or a homeomorphism from the triangulated exterior to the diagrammatic exterior.",
   "Boundary components 2 and 3 still require corresponding simultaneous pair normalizations and explicit conjugacy/normal-closure certificates."
  ],
  "source_certificates":{
   "stage329":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
   "stage443":"certificados/borromean_stage443_peripheral_commutator_identities.json",
   "stage445":"certificados/borromean_stage445_common_marking_peripheral_audit.json",
   "stage447":"certificados/borromean_stage447_homological_meridian_shear_audit.json"
  },
  "verifier":"scripts/borromean_stage448_simultaneous_peripheral_normalization.py"
 }
 out=ROOT/"certificados/borromean_stage448_simultaneous_peripheral_normalization.json"
 out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print("Boundary 1 based meridian = m2 * lambda2 — PASS")
 print("Boundary 1 based longitude = q * lambda2^-1 * q^-1 — PASS")
 print("Longitude shear correction gives normalized meridian — PASS")
 print("Both normalized peripheral generators are simultaneously conjugated by q — PASS")
 print("Based commutator is explicitly one conjugate of R2 inverse — PASS")
 print("One-cell normal-closure witness R2 verifies the meridian correction — PASS")
 print("Stage 448: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__": main()
