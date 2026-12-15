#!/usr/bin/env python3
"""Stage 446: certify peripheral commutativity from the actual boundary tori.

This is a topological certificate, not a Dehn-reduction heuristic:
each boundary component is a torus, Stage 434 proves the meridian lift and
primitive kernel longitude form an integral H1 basis, and Stage 438 transports
both loops to the same compact-core basepoint along the same global tree.
Since pi1(T^2) = H1(T^2;Z) = Z^2, the two based elements commute on T^2.
Functoriality of inclusion then makes their commutator trivial in pi1(core).
Stage 445's single global free-group marking transports that same identity
to the Wirtinger presentation. No claim of an explicit van Kampen factorization
in the three Wirtinger relators is made here.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def load(name):return json.loads((ROOT/"certificados"/name).read_text())
def inv(w):return [(g,-s) for g,s in reversed(w)]
def red(w):
 out=[]
 for g,s in w:
  if out and out[-1][0]==g and out[-1][1]==-s:out.pop()
  else:out.append((g,s))
 return out
def cat(*ws):return red([x for w in ws for x in w])
def fmt(w):return " ".join(g if s==1 else g+"^-1" for g,s in w) or "1"
def main():
 c422=load("borromean_stage422_all_cusp_tori.json")
 c434=load("borromean_stage434_integral_peripheral_bases.json")
 c435=load("borromean_stage435_oriented_boundary_fundamental_cycles.json")
 c437=load("borromean_stage437_ambient_induced_boundary_orientations.json")
 c438=load("borromean_stage438_based_peripheral_words_all_tori.json")
 c445=load("borromean_stage445_common_marking_peripheral_audit.json")
 assert c422["status"]=="all_three_ideal_cusp_links_certified_as_tori"
 assert c434["status"]=="verified_integral_meridian_longitude_basis_pairs_up_to_surface_orientation"
 assert c438["status"]=="verified_based_peripheral_words_for_all_three_boundary_tori"
 assert c445["status"]=="verified_single_global_marking_audit_with_positive_longitude_conjugacy"
 assert c445["fixed_marking"]=="component_markings['1']"
 out=[]
 for i in (1,2,3):
  t=next(x for x in c422["cusp_records"] if int(x["cusp_id"])==i)
  b=next(x for x in c434["components"] if int(x["boundary_component"])==i)
  srf=next(x for x in c435["components"] if int(x["boundary_component"])==i)
  o=next(x for x in c437["components"] if int(x["boundary_component"])==i)
  p=next(x for x in c438["components"] if int(x["boundary_component"])==i)
  w=next(x for x in c445["results"] if int(x["boundary_component"])==i)
  assert t["connected"] and t["orientable"] and t["euler_characteristic"]==0 and t["classification"]=="closed_connected_orientable_surface_of_genus_one"
  assert b["checks"]["meridian_and_kernel_classes_form_integral_basis"]
  assert b["checks"]["kernel_generator_primitive_mod_relations"]
  assert srf["checks"]["orientation_propagation_consistent"] and srf["checks"]["fundamental_2_chain_has_zero_boundary_integrally"]
  assert o["checks"]["ambient_boundary_orientation_is_coherent"] and o["checks"]["induced_boundary_cycle_matches_stage435_up_to_global_sign"]
  assert o["checks"]["fundamental_2_chain_has_zero_boundary_integrally"]
  assert p["checks"]["both_chains_closed"] and p["checks"]["both_chains_reconstructed_exactly"]
  assert p["checks"]["based_loops_use_common_global_pi1_tree"]
  assert p["common_core_basepoint"]==c438["common_basepoint"]
  assert w["common_marking"]=="component_markings['1']"
  assert w["homology_matches_expected_labels"]
  mu=[(g,int(s)) for g,s in w["meridian_word_common_marking"]]
  lo=[(g,int(s)) for g,s in w["longitude_word_common_marking"]]
  comm=cat(mu,lo,inv(mu),inv(lo))
  assert comm==[(g,int(s)) for g,s in w["based_pair_commutator"]]
  # These are the exact words after applying the single global marking.
  out.append({
   "boundary_component":i,
   "matched_meridian":w["matched_wirtinger_meridian"],
   "common_basepoint":c438["common_basepoint"],
   "meridian_word":fmt(mu),
   "longitude_kernel_word":fmt(lo),
   "commutator_word":fmt(comm),
   "commutator_word_length":len(comm),
   "torus_homology_basis_verified":True,
   "same_based_path_to_common_basepoint":True,
   "commutator_trivial_in_pi1_boundary_torus":True,
   "commutator_trivial_in_pi1_compact_core":True,
   "commutator_trivial_in_wirtinger_group_under_fixed_marking":True,
   "proof":"The two classes form a Z-basis of H1(T_i;Z), and T_i is a torus. Thus pi1(T_i) is abelian and the corresponding based elements commute. Both loops are transported by the same basepoint path, so their images in pi1(core) still commute. The single fixed Stage 445 marking is an isomorphism, hence preserves this identity."
  })
 payload={
  "stage":446,
  "status":"verified_peripheral_commutativity_for_all_three_boundary_tori",
  "fixed_global_marking":"component_markings['1']",
  "source_certificates":{
   "stage422":"certificados/borromean_stage422_all_cusp_tori.json",
   "stage434":"certificados/borromean_stage434_integral_peripheral_bases.json",
   "stage435":"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json",
   "stage437":"certificados/borromean_stage437_ambient_induced_boundary_orientations.json",
   "stage438":"certificados/borromean_stage438_based_peripheral_words_all_tori.json",
   "stage445":"certificados/borromean_stage445_common_marking_peripheral_audit.json"
  },
  "components":out,
  "theorem":"For each i, the two Stage 434 peripheral classes form an integral basis of H1(T_i;Z). Since T_i is a torus, its fundamental group is canonically isomorphic to H1(T_i;Z), hence is abelian. The based representatives from Stage 438 use the same path from the boundary basepoint to the common core basepoint, so their images commute in pi1(core). The Stage 445 fixed marking is a group isomorphism and carries each commutator to the identity in the Wirtinger group.",
  "logical_scope":"This proves the three based meridian/primitive-kernel-longitude pairs commute in the group of the compact core and in the single globally marked Wirtinger presentation. It does not by itself identify every based meridian with its named Wirtinger generator or every longitude with a chosen preferred-longitude word.",
  "limitations":[
   "No explicit product of conjugates of the three Wirtinger relators (van Kampen certificate) is constructed in this stage.",
   "The meridian conjugacy identifications for boundary components 1 and 3 remain open.",
   "The preferred-longitude word identifications for boundary components 2 and 3 remain open; boundary 1 has the positive conjugacy-to-inverse certificate from Stage 445.",
   "No ambient isotopy or diagram-to-triangulation homeomorphism is constructed."
  ],
  "verifier":"scripts/borromean_stage446_peripheral_commutativity_from_tori.py"
 }
 outpath=ROOT/"certificados/borromean_stage446_peripheral_commutativity_from_tori.json"
 outpath.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 for x in out:
  print("Boundary",x["boundary_component"],"commutator length",x["commutator_word_length"],"trivial by torus pi1 — PASS")
 print("All three peripheral pairs commute under one global Wirtinger marking — PASS")
 print("Stage 446: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__":main()
