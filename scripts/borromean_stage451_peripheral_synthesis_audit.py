#!/usr/bin/env python3
"""Stage 451: cross-certificate synthesis audit for all three Borromean peripheral tori.

This checks consistency of already verified certificates; it does not replace their
individual chain, Smith-normal-form, or free-word verifiers.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name): return json.loads((ROOT/"certificados"/name).read_text())
def main():
 c422=load("borromean_stage422_all_cusp_tori.json")
 c430=load("borromean_stage430_integral_core_h1_smith.json")
 c431=load("borromean_stage431_integral_boundary_h1_maps.json")
 c433=load("borromean_stage433_boundary_torus_meridian_matching.json")
 c434=load("borromean_stage434_integral_peripheral_bases.json")
 c437=load("borromean_stage437_ambient_induced_boundary_orientations.json")
 c438=load("borromean_stage438_based_peripheral_words_all_tori.json")
 c448=load("borromean_stage448_simultaneous_peripheral_normalization.json")
 c449=load("borromean_stage449_simultaneous_peripheral_normalization_boundary3.json")
 c450=load("borromean_stage450_simultaneous_peripheral_normalization_boundary2.json")
 assert c422["status"]=="all_three_ideal_cusp_links_certified_as_tori"
 assert c430["integral_homology"]["conclusion"]=="H1(M;Z) is free abelian of rank 3."
 assert c430["smith_nonunit_invariant_factors"]==[]
 assert c433["checks"]["bijection_between_three_boundary_tori_and_three_meridians"]
 assert c433["checks"]["meridian_basis_is_unimodular"]
 expected={1:"m2",2:"m1",3:"m3"}
 def by_component(doc,key="components"):
  return {int(x["boundary_component"]):x for x in doc[key]}
 cusp={int(x["cusp_id"]):x for x in c422["cusp_records"]}
 b431=by_component(c431)
 b434=by_component(c434)
 b437=by_component(c437)
 b438=by_component(c438)
 for i,m in expected.items():
  assert cusp[i]["classification"]=="closed_connected_orientable_surface_of_genus_one"
  assert cusp[i]["betti_numbers_over_Q"]=={"b0":1,"b1":2,"b2":1}
  assert b431[i]["source_presentation"]["integral_homology_conclusion"]=="H1 of this boundary component is Z^2, with no torsion."
  assert b431[i]["all_source_relations_map_to_zero"]
  assert b431[i]["image_rank"]==1
  assert b434[i]["matched_wirtinger_meridian"]==m
  assert all(b434[i]["checks"].values())
  assert b437[i]["matched_wirtinger_meridian"]==m
  assert b437[i]["cup_meridian_longitude_in_ambient_induced_orientation"]==1
  assert b437[i]["intersection_matrix_ambient_orientation"]==[[0,1],[-1,0]]
  assert b438[i]["matched_wirtinger_meridian_line"]==m
  assert all(b438[i]["checks"].values())
 norm={1:c448,2:c450,3:c449}
 for i,doc in norm.items():
  assert doc["status"]==f"verified_simultaneous_peripheral_pair_normalization_boundary_{i}"
  assert doc["matched_wirtinger_component"]==int(expected[i][1])
  assert all(doc["checks"].values())
  assert doc["fixed_global_marking"]=="component_markings['1']"
  assert doc["normalization"]["both_pair_entries_simultaneously_conjugated_by_q"] if i in (1,3) else doc["normalization"]["peripheral_pair_identification_verified"]
 # Every based longitude uses the inverse preferred longitude, coherently across all tori.
 assert all(doc["normalization"].get("based_longitude_equals_q_lambda2_inverse_q_inverse",False) if i==1 else
            doc["normalization"].get("longitude_equals_preferred_inverse_modulo_R3",False) if i==2 else
            doc["normalization"].get("based_longitude_is_q_lambda3_inverse_q_inverse",False)
            for i,doc in norm.items())
 payload={
  "stage":451,
  "status":"verified_cross_certificate_synthesis_all_three_peripheral_tori",
  "scope":"Cross-certificate consistency audit only; all detailed computations remain certified by their source-stage verifiers.",
  "global_topology":{"boundary_tori":3,"each_is_connected_closed_orientable_genus_one":True,"core_H1":"Z^3","boundary_H1_each":"Z^2"},
  "matching":{"boundary_1":"Wirtinger m2","boundary_2":"Wirtinger m1","boundary_3":"Wirtinger m3","bijection":True},
  "peripheral_conventions":{"meridian_longitude_intersection":1,"ambient_intersection_matrix":[[0,1],[-1,0]],"based_longitudes":"inverse of preferred Wirtinger longitudes on all three tori","common_marking":"component_markings['1']"},
  "normalizations":{
   "boundary_1":{"target_pair":"(m2,lambda2^-1)","simultaneous_conjugacy":True,"relator_cells":1},
   "boundary_2":{"target_pair":"(m1,lambda1^-1)","simultaneous_identification_in_presented_group":True,"relator_cells":3},
   "boundary_3":{"target_pair":"(m3,lambda3^-1)","simultaneous_conjugacy":True,"relator_cells":1}
  },
  "checks":{
   "all_three_cusp_links_are_tori":True,
   "core_integral_H1_is_Z3_without_torsion":True,
   "all_boundary_integral_H1_are_Z2_without_torsion":True,
   "all_boundary_inclusion_maps_have_rank_one":True,
   "three_tori_match_bijectively_to_named_meridian_lines":True,
   "all_three_integral_peripheral_bases_verified":True,
   "all_three_ambient_intersection_pairings_equal_plus_one":True,
   "all_three_based_word_pairs_use_same_global_marking":True,
   "all_three_simultaneous_peripheral_normalizations_verified":True,
   "longitude_orientation_convention_is_consistent":True
  },
  "limitations":[
   "This is a cross-certificate consistency audit, not an independent recomputation of the full chain complexes, Smith normal forms, or Tietze/Nielsen transformations.",
   "The algebraic peripheral identifications are in the fixed Wirtinger presentation and do not construct an ambient homeomorphism or isotopy from the semisimplicial compact core to the diagrammatic link exterior.",
   "The longitude is inverse to the preferred Wirtinger longitude under the current outward-normal-first boundary orientation convention; reversing the global ambient orientation reverses all intersection signs coherently.",
   "No Jones or Alexander polynomial has been computed in this stage."
  ],
  "source_certificates":{
   "stage422":"certificados/borromean_stage422_all_cusp_tori.json",
   "stage430":"certificados/borromean_stage430_integral_core_h1_smith.json",
   "stage431":"certificados/borromean_stage431_integral_boundary_h1_maps.json",
   "stage433":"certificados/borromean_stage433_boundary_torus_meridian_matching.json",
   "stage434":"certificados/borromean_stage434_integral_peripheral_bases.json",
   "stage437":"certificados/borromean_stage437_ambient_induced_boundary_orientations.json",
   "stage438":"certificados/borromean_stage438_based_peripheral_words_all_tori.json",
   "stage448":"certificados/borromean_stage448_simultaneous_peripheral_normalization.json",
   "stage449":"certificados/borromean_stage449_simultaneous_peripheral_normalization_boundary3.json",
   "stage450":"certificados/borromean_stage450_simultaneous_peripheral_normalization_boundary2.json"
  },
  "verifier":"scripts/borromean_stage451_peripheral_synthesis_audit.py"
 }
 out=ROOT/"certificados/borromean_stage451_peripheral_synthesis_audit.json"
 out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
 print("Three cusp links, integral homology and meridian matching — PASS")
 print("Three integral peripheral bases and ambient intersection signs — PASS")
 print("Common based marking and all three pair normalizations — PASS")
 print("Longitude orientation convention coherent — PASS")
 print("Stage 451: PASS")
 print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__": main()
