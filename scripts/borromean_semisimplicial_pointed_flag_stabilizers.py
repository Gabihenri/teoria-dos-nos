#!/usr/bin/env python3
"""Stage 307: stabilizers of pointed barycentric flags in the D8 action."""
import json
from collections import Counter, defaultdict
from pathlib import Path

import borromean_semisimplicial_automorphism_group as group_data
from borromean_semisimplicial_barycentric_flags import induced_flag_action, compose_maps


def main():
    maps=group_data.enumerate_maps()
    actions=[]
    flags=None
    for mapping in maps:
        action,current=induced_flag_action(mapping)
        flags=current if flags is None else flags
        assert current==flags
        actions.append(action)
    identity=next(i for i,a in enumerate(actions)
                  if all(a[x]==x for x in flags))
    r,s=6,2
    rinv=7
    # Enumerate the group elements which conjugate r to r^{-1}.
    conjugators=[]
    for h in range(8):
        candidate=compose_maps(actions[h],compose_maps(actions[r],actions[h]))
        if candidate==actions[rinv]:
            conjugators.append(h)
    assert conjugators

    def orbit(f):
        return {actions[g][f] for g in range(8)}
    unseen=set(flags)
    orbits=[]
    while unseen:
        f=min(unseen)
        O=orbit(f)
        orbits.append((f,O))
        unseen-=O
    assert len(orbits)==len({tuple(sorted(O)) for _,O in orbits})
    orbit_sizes=Counter(len(O) for _,O in orbits)
    assert sum(k*v for k,v in orbit_sizes.items())==144

    records=[]
    for f in sorted(flags):
        stabilizer=[g for g in range(8) if actions[g][f]==f]
        allowed=[g for g in stabilizer if g in conjugators]
        records.append({
          "flag":[list(f[0]),f[1],list(f[2])],
          "stabilizer_indices":stabilizer,
          "stabilizer_order":len(stabilizer),
          "contains_conjugator_r_to_r_inverse":bool(allowed),
          "conjugators_in_stabilizer":allowed
        })
    marked_without_conjugator=[x for x in records
                               if not x["contains_conjugator_r_to_r_inverse"]]
    stabilizer_distribution=Counter(tuple(x["stabilizer_indices"]) for x in records)
    assert marked_without_conjugator
    # Verify a marked flag is fixed by its stabilizer and no allowed conjugator.
    chosen=marked_without_conjugator[0]
    chosen_flag=(tuple(chosen["flag"][0]),chosen["flag"][1],tuple(chosen["flag"][2]))
    assert all(actions[g][chosen_flag]==chosen_flag for g in chosen["stabilizer_indices"])
    assert all(g not in conjugators for g in chosen["stabilizer_indices"])

    payload={
      "stage":307,
      "status":"pointed_barycentric_flag_stabilizers_computed",
      "action_set":"144 complete flags (v,e,T) on the strand-cusp triangulation",
      "group":{"type":"D8","order":8,"r_index":r,"s_index":s,"r_inverse_index":rinv,
               "all_conjugators_r_to_r_inverse":conjugators},
      "flag_orbits":{"number":len(orbits),"sizes":sorted(orbit_sizes.elements()),
                     "size_distribution":{str(k):v for k,v in sorted(orbit_sizes.items())}},
      "stabilizers":{
        "distinct_subgroups":[list(k) for k in sorted(stabilizer_distribution)],
        "distribution_by_subgroup":{",".join(map(str,k)):v for k,v in sorted(stabilizer_distribution.items())},
        "distribution_by_order":{str(k):sum(1 for x in records if x["stabilizer_order"]==k)
                                 for k in sorted({x["stabilizer_order"] for x in records})}
      },
      "example_pointed_flag_without_conjugator":chosen,
      "count_flags_whose_stabilizer_excludes_all_conjugators":len(marked_without_conjugator),
      "conclusion":{
        "a_distinguished_flag_can_break_the_internal_conjugacy_as_a_pointed_combinatorial_structure":True,
        "this_is_not_yet_a_peripheral_meridian_longitude_marking":True,
        "it_does_not_identify_the_flag_with_a_named_point_or_arc_in_the_original_link_complement":True
      },
      "verification":{"all_144_flags_partitioned_into_orbits":True,
                      "stabilizers_computed_for_every_flag":True,
                      "conjugator_test_is_exact_permutation_equality":True},
      "limits":[
        "A distinguished barycentric flag is a combinatorial basepoint/flag marking only.",
        "No geometric realization of the chosen flag in the original link complement is asserted.",
        "No identification with Meilhan meridians, peripheral slopes, ambient isotopy classes, or hyperbolic isometries is inferred."
      ],
      "verifier":"scripts/borromean_semisimplicial_pointed_flag_stabilizers.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_pointed_flag_stabilizers_stage307.json").write_text(
      json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("D8 conjugators taking r to r^-1:",conjugators)
    print("Flag orbit size distribution:",dict(sorted(orbit_sizes.items())))
    print("Stabilizer order distribution:",dict(payload["stabilizers"]["distribution_by_order"]))
    print("Flags whose stabilizer excludes all conjugators:",len(marked_without_conjugator))
    print("Example pointed flag:",chosen)
    print("Stage 307 pointed-flag stabilizers: PASS")


if __name__=="__main__":
    main()
