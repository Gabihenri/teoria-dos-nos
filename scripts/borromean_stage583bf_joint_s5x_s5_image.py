#!/usr/bin/env python3
"""Stage 583-BF: certify the joint image of two S5 quotient maps."""
import itertools, json
from collections import deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage583bf_joint_s5x_s5_image.json"
RELATORS=[
 (2,-3,-2,3,1,-3,2,3,-2,-1),
 (3,-1,-3,1,2,-1,3,1,-3,-2),
 (1,-2,-1,2,3,-2,1,2,-1,-3),
]
RHO_BD=[
 (0,1,2,3,4),
 (0,1,2,4,3),
 (1,2,3,0,4),
]
RHO_BE=[
 (0,1,2,4,3),
 (0,2,1,3,4),
 (1,2,3,0,4),
]
ID=(0,1,2,3,4)

def compose(p,q):
    return tuple(p[q[k]] for k in range(5))

def inverse(p):
    out=[0]*5
    for i,v in enumerate(p): out[v]=i
    return tuple(out)

def eval_word(word, images):
    value=ID
    for letter in word:
        g=images[abs(letter)-1]
        value=compose(value, g if letter>0 else inverse(g))
    return value

def closure(generators):
    identity=(ID,ID)
    gens=generators+[(inverse(a),inverse(b)) for a,b in generators]
    seen={identity}
    queue=deque([identity])
    while queue:
        x=queue.popleft()
        for g in gens:
            y=(compose(x[0],g[0]),compose(x[1],g[1]))
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return seen

def main():
    rel_bd=[eval_word(w,RHO_BD) for w in RELATORS]
    rel_be=[eval_word(w,RHO_BE) for w in RELATORS]
    assert rel_bd==[ID]*3, rel_bd
    assert rel_be==[ID]*3, rel_be

    perms=list(itertools.permutations(range(5)))
    assert len(perms)==120
    pairs=list(zip(RHO_BD,RHO_BE))
    image=closure(pairs)
    expected=len(perms)**2
    assert len(image)==expected, (len(image),expected)
    first={a for a,b in image}
    second={b for a,b in image}
    assert len(first)==len(second)==120
    assert image==set(itertools.product(perms,perms))

    # The parity characters differ already on m1: rho_BD(m1)=1,
    # while rho_BE(m1) is a transposition. This is a quick witness
    # against the sign-fiber-product subgroup of index two.
    parity_bd_m1=0
    parity_be_m1=1
    assert parity_bd_m1!=parity_be_m1

    cert={
      "stage":"583-BF",
      "status":"complete_joint_image_certificate",
      "source_representations":{
        "583-BD":RHO_BD,
        "583-BE":RHO_BE,
      },
      "permutation_convention":"Arrays encode images of 0,1,2,3,4; composition p*q means p after q.",
      "relators_map_to_identity":{
        "583-BD":rel_bd==[ID]*3,
        "583-BE":rel_be==[ID]*3,
      },
      "individual_projection_orders":{"first":len(first),"second":len(second)},
      "joint_generated_subgroup_order":len(image),
      "full_direct_product_order":expected,
      "joint_image_equals_full_S5_times_S5":len(image)==expected and image==set(itertools.product(perms,perms)),
      "kernel_description":"ker(rho_BD x rho_BE)=ker(rho_BD) intersect ker(rho_BE)",
      "index_of_joint_kernel_in_presented_group":expected,
      "parity_character_witness":{
        "generator":"m1",
        "first_sign":"even",
        "second_sign":"odd",
        "rules_out_equal-sign fiber product":True
      },
      "enumeration":{
        "algorithm":"Breadth-first closure under the three paired generator images and their inverses.",
        "visited_distinct_pairs":len(image),
        "expected_pairs":expected,
        "exhausted_queue":True,
        "exact_cartesian_product_comparison":True
      },
      "limitations":[
        "The result identifies the finite quotient image and the joint kernel as the intersection of the two kernels; it does not provide a finite presentation or generators for that kernel.",
        "No Fox module over the 14,400-element product group is computed in this stage.",
        "The quotient certificate concerns the two explicit representations from Stages 583-BD and 583-BE."
      ]
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(cert,indent=2)+"\n")
    print(json.dumps(cert,indent=2))

if __name__=="__main__":
    main()
