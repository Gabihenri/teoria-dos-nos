#!/usr/bin/env python3
"""Stage 576: bounded simultaneous based-peripheral lift search.

Searches signed cyclic Nielsen-type maps with generator conjugators of length
<=1. For each of the three actual based peripheral pairs, one common
base-path conjugator (length <=2) must transport meridian and longitude
simultaneously modulo an explicit normal-closure product of <=2 cells.
The map and its free-group inverse must also preserve all presentation relators
modulo that same bounded normal-closure dictionary.

A negative result is strictly bounded and is not a non-existence theorem.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage576_simultaneous_based_peripheral_lift.json"

def red(w):
    z=[]
    for x in w:
        if z and z[-1]==-x: z.pop()
        else: z.append(x)
    return tuple(z)

def inv(w): return tuple(-x for x in reversed(w))
def mul(*ws): return red(tuple(x for w in ws for x in w))
def sub(w,images):
    return red(tuple(x for a in w for x in
        (images[abs(a)] if a>0 else inv(images[abs(a)]))))

def parse_word(word):
    return red(tuple((1 if e>0 else -1)*int(g[1:])
                     for g,e in word))

def words_ball(radius):
    alphabet=(1,-1,2,-2,3,-3)
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(alphabet,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out

def conjugate(c,w): return mul(c,w,inv(c))

def images_for(signs,ws):
    return {i:conjugate(ws[i-1],((i%3+1)*signs[i-1],))
            for i in (1,2,3)}

def inverse_images(signs,ws,images):
    result={}
    for i in (1,2,3):
        j=i%3+1
        phi_w=sub(ws[i-1],images)
        result[j]=mul(inv(phi_w),(i*signs[i-1],),phi_w)
    return result

def main():
    stage329=json.loads((CERT/"borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    h1=json.loads((CERT/"borromean_stage412_signed_cyclic_action_h1.json").read_text())
    c448=json.loads((CERT/"borromean_stage448_simultaneous_peripheral_normalization.json").read_text())
    c449=json.loads((CERT/"borromean_stage449_simultaneous_peripheral_normalization_boundary3.json").read_text())
    c450=json.loads((CERT/"borromean_stage450_simultaneous_peripheral_normalization_boundary2.json").read_text())
    st571=json.loads((CERT/"borromean_van_kampen_conjugated_lift_stage571.json").read_text())
    assert stage329["stage"]==329 and h1["stage"]==412 and st571["stage"]==571

    rels=[parse_word(stage329["target_presentation"]["relators"][f"R{i}"])
          for i in (1,2,3)]
    cell_conjugators=words_ball(2)
    cells=[]
    for ri,r in enumerate(rels,1):
        for c in cell_conjugators:
            for orientation in (1,-1):
                base=r if orientation==1 else inv(r)
                cells.append((conjugate(c,base),
                    {"relator":f"R{ri}","orientation":orientation,"conjugator":list(c)}))
    normal={}
    for w,cell in cells:
        normal.setdefault(w,{"cells":[cell]})
    for w1,c1 in cells:
        for w2,c2 in cells:
            normal.setdefault(mul(w1,w2),{"cells":[c1,c2]})

    # All based peripheral words and their common global marking.
    peripheral=[
      {"boundary":1,"component":2,"meridian":parse_word(c448["based_meridian_lift"]),
       "longitude":parse_word(c448["based_longitude"]),
       "target_longitude":parse_word(c448["preferred_longitude_target"])},
      {"boundary":2,"component":1,"meridian":parse_word(c450["based_meridian"]),
       "longitude":parse_word(c450["based_longitude"]),
       "target_longitude":parse_word(c450["preferred_longitude_target"])},
      {"boundary":3,"component":3,"meridian":parse_word(c449["based_meridian_lift"]),
       "longitude":parse_word(c449["based_longitude"]),
       "target_longitude":parse_word(c449["preferred_longitude_target"])}
    ]
    by_component={p["component"]:p for p in peripheral}
    gen_ball=words_ball(2)
    basepath_ball=words_ball(2)
    sign_cases=((1,-1,-1),(-1,1,-1),(-1,-1,1))

    max_normal_word_length=max(map(len,normal))
    tested=0
    forward_length_pruned=0
    forward_dictionary_lookups=0
    inverse_length_pruned=0
    inverse_dictionary_lookups=0
    relator_forward_pass=0
    relator_two_sided_pass=0
    all_three_pairs_pass=0
    certified=[]
    per_sign=[]
    for signs in sign_cases:
        sign_counts={"signs":list(signs),"maps_tested":0,
          "forward_length_pruned":0,"forward_dictionary_rejected":0,"forward_relator_pass":0,"inverse_length_pruned":0,"inverse_dictionary_rejected":0,"two_sided_relator_pass":0,
          "all_three_peripheral_pairs_pass":0}
        for ws in itertools.product(gen_ball,repeat=3):
            tested+=1
            sign_counts["maps_tested"]+=1
            images=images_for(signs,ws)
            forward_words=[sub(r,images) for r in rels]
            # Exact necessary condition relative to this finite dictionary.
            if any(len(w)>max_normal_word_length for w in forward_words):
                forward_length_pruned+=1
                sign_counts["forward_length_pruned"]+=1
                continue
            forward_dictionary_lookups+=len(forward_words)
            forward=[normal.get(w) for w in forward_words]
            if any(x is None for x in forward):
                sign_counts["forward_dictionary_rejected"]+=1
                continue
            relator_forward_pass+=1
            sign_counts["forward_relator_pass"]+=1
            invmap=inverse_images(signs,ws,images)
            backward_words=[sub(r,invmap) for r in rels]
            if any(len(w)>max_normal_word_length for w in backward_words):
                inverse_length_pruned+=1
                sign_counts["inverse_length_pruned"]+=1
                continue
            inverse_dictionary_lookups+=len(backward_words)
            backward=[normal.get(w) for w in backward_words]
            if any(x is None for x in backward):
                sign_counts["inverse_dictionary_rejected"]+=1
                continue
            relator_two_sided_pass+=1
            sign_counts["two_sided_relator_pass"]+=1

            pair_witnesses=[]
            all_pairs=True
            for p in peripheral:
                source_component=p["component"]
                target_component=source_component%3+1
                epsilon=signs[source_component-1]
                target=by_component[target_component]
                target_mu=(target_component*epsilon,)
                target_lon=target["target_longitude"]
                if epsilon==-1: target_lon=inv(target_lon)
                mapped_mu=sub(p["meridian"],images)
                mapped_lon=sub(p["longitude"],images)
                witnesses=[]
                for z in basepath_ball:
                    mu_defect=mul(mapped_mu,inv(conjugate(z,target_mu)))
                    lon_defect=mul(mapped_lon,inv(conjugate(z,target_lon)))
                    wm=normal.get(mu_defect)
                    wl=normal.get(lon_defect)
                    if wm is not None and wl is not None:
                        witnesses.append({"base_path_conjugator":list(z),
                          "meridian_defect_cells":wm["cells"],
                          "longitude_defect_cells":wl["cells"]})
                        break
                if not witnesses:
                    all_pairs=False
                    pair_witnesses.append({"boundary":p["boundary"],
                      "source_component":source_component,
                      "target_component":target_component,
                      "orientation_sign":epsilon,"simultaneous_pair_transport":False})
                    break
                pair_witnesses.append({"boundary":p["boundary"],
                  "source_component":source_component,
                  "target_component":target_component,
                  "orientation_sign":epsilon,"simultaneous_pair_transport":True,
                  **witnesses[0]})
            if all_pairs:
                all_three_pairs_pass+=1
                sign_counts["all_three_peripheral_pairs_pass"]+=1
                if len(certified)<5:
                    certified.append({"signs":list(signs),
                      "generator_conjugators":[list(w) for w in ws],
                      "forward_relator_fillings":[x["cells"] for x in forward],
                      "inverse_relator_fillings":[x["cells"] for x in backward],
                      "peripheral_pair_witnesses":pair_witnesses})
        per_sign.append(sign_counts)

    payload={
      "stage":576,
      "status":"bounded_simultaneous_based_peripheral_lift_search_completed",
      "inputs":[
        "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "certificados/borromean_stage412_signed_cyclic_action_h1.json",
        "certificados/borromean_stage448_simultaneous_peripheral_normalization.json",
        "certificados/borromean_stage449_simultaneous_peripheral_normalization_boundary3.json",
        "certificados/borromean_stage450_simultaneous_peripheral_normalization_boundary2.json",
        "certificados/borromean_van_kampen_conjugated_lift_stage571.json"
      ],
      "search":{
        "candidate_form":"m_i -> w_i*m_(i+1)^epsilon_i*w_i^-1",
        "sign_patterns":[list(s) for s in sign_cases],
        "generator_conjugator_radius":2,
        "generator_conjugators_per_generator":len(gen_ball),
        "candidate_maps_tested":tested,
        "base_path_conjugator_radius":2,
        "base_path_conjugators_per_pair":len(basepath_ball),
        "van_kampen_cell_conjugator_radius":2,
        "maximum_cells_per_word":2,
        "distinct_normal_closure_words":len(normal),
        "maximum_dictionary_word_length":max_normal_word_length,
        "safe_pruning_rule":"Skip lookup only when a reduced defect exceeds the maximum length of every finite-dictionary key.",
        "pair_test":"For each source boundary, one common base-path conjugator must carry its based meridian and based longitude to the signed target pair, with both defects in the bounded normal-closure dictionary.",
        "map_test":"All three relators and all three inverse-map relators must lie in the same bounded normal-closure dictionary."
      },
      "summary":{
        "candidate_maps_tested":tested,
        "forward_candidates_pruned_by_length":forward_length_pruned,
        "forward_dictionary_lookups":forward_dictionary_lookups,
        "inverse_candidates_pruned_by_length":inverse_length_pruned,
        "inverse_dictionary_lookups":inverse_dictionary_lookups,
        "maps_passing_forward_relator_test":relator_forward_pass,
        "maps_passing_forward_and_inverse_relator_tests":relator_two_sided_pass,
        "maps_passing_all_three_simultaneous_based_peripheral_pairs":all_three_pairs_pass,
        "certified_isomorphism_and_peripheral_lifts":len(certified),
        "full_normal_closure_decided":False
      },
      "per_sign_pattern":per_sign,
      "certified_candidates":certified,
      "interpretation":[
        "Length pruning is exact relative to the finite dictionary and cannot remove a candidate that could pass its membership test.",
        "Every accepted candidate would carry explicit bounded van Kampen witnesses for the relators, inverse relators, and both entries of each based peripheral pair.",
        "A common conjugator is required for meridian and longitude on each boundary torus, rather than separate conjugators for the two entries.",
        "The search uses the actual based words from Stages 448-450 and the common boundary-to-Wirtinger marking from Stage 451.",
        "Failure excludes only this finite map, base-path, and filling budget; it is not a theorem that no peripheral-preserving automorphism exists."
      ],
      "limitations":[
        "Generator conjugators have length at most 2.",
        "Base-path conjugators and van Kampen cell conjugators have length at most 2.",
        "Only products of at most two conjugates of defining relators are admitted.",
        "The full normal closure and arbitrary automorphisms of the group are not classified.",
        "No ambient homeomorphism or isotopy is constructed."
      ],
      "next":"Stage 577 should seek stronger necessary conditions from the Alexander module or Fox calculus; retain exact length pruning as a verified baseline."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()
