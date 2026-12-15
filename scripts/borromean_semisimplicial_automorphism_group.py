#!/usr/bin/env python3
"""Compute the group law and peripheral-action kernel of Stage 297 automorphisms."""
from itertools import permutations
import json
from pathlib import Path

import borromean_semisimplicial_automorphisms as base


def enumerate_maps():
    table = base.pairing_table()
    maps = {}
    for target in range(8):
        for perm in permutations(range(4)):
            result = base.propagate(target, perm, table)
            if result is None:
                continue
            tet, vertex = result
            key = tuple((tet[t], vertex[t]) for t in range(8))
            maps[key] = (tet, vertex)
    assert len(maps) == 8
    return [maps[k] for k in sorted(maps)]


def key_of(mapping):
    tet, vertex = mapping
    return tuple((tet[t], vertex[t]) for t in range(8))


def compose(f, g):
    """Return f after g, with local vertex maps composed in the right fibers."""
    ft, fv = f
    gt, gv = g
    out_t, out_v = {}, {}
    for t in range(8):
        mid = gt[t]
        out_t[t] = ft[mid]
        out_v[t] = tuple(fv[mid][gv[t][v]] for v in range(4))
    return out_t, out_v


def identity():
    return ({t:t for t in range(8)},
            {t:tuple(range(4)) for t in range(8)})


def peripheral_matrix(mapping, cusps, cusp_of, strand_id):
    tet, vertex = mapping
    vertex_map = base.induced_cusp_vertex_map(tet, vertex)
    edge_map = base.induced_edge_map(tet, vertex)
    image_mu = base.push_chain(base.cusp.mu, edge_map, vertex_map)
    image_lam = base.push_chain(base.cusp.lam, edge_map, vertex_map)
    return (
        (base.evaluate(base.cusp.u_mu, image_mu),
         base.evaluate(base.cusp.u_mu, image_lam)),
        (base.evaluate(base.cusp.u_lambda, image_mu),
         base.evaluate(base.cusp.u_lambda, image_lam)),
    )


def main():
    maps = enumerate_maps()
    keys = [key_of(x) for x in maps]
    index = {key:i for i,key in enumerate(keys)}
    identity_index = index[key_of(identity())]
    assert identity_index >= 0

    table = base.pairing_table()
    cusps, cusp_of = base.ideal_cusp_partition(table)
    strand_id = next(i for i,g in enumerate(cusps) if len(g)==24)
    crossing_ids = [i for i,g in enumerate(cusps) if len(g)==4]

    matrices = [peripheral_matrix(x,cusps,cusp_of,strand_id) for x in maps]
    swaps = []
    for i,(tet,vertex) in enumerate(maps):
        induced=[]
        for group in cusps:
            ids={cusp_of[(tet[t],vertex[t][v])] for t,v in group}
            assert len(ids)==1
            induced.append(next(iter(ids)))
        swaps.append(induced[crossing_ids[0]]==crossing_ids[1])

    multiplication=[]
    for i,f in enumerate(maps):
        row=[]
        for j,g in enumerate(maps):
            row.append(index[key_of(compose(f,g))])
        multiplication.append(row)
    assert all(sorted(row)==list(range(8)) for row in multiplication)
    assert all(multiplication[identity_index][i]==i and
               multiplication[i][identity_index]==i for i in range(8))

    orders=[]
    for i in range(8):
        x=identity_index
        for n in range(1,17):
            x=multiplication[x][i]
            if x==identity_index:
                orders.append(n)
                break
        else:
            raise AssertionError("element order > 16")

    abelian=all(multiplication[i][j]==multiplication[j][i]
                for i in range(8) for j in range(8))
    order2=sum(o==2 for o in orders)
    max_order=max(orders)
    if abelian and max_order==2:
        group_type="C2 x C2 x C2"
    elif abelian and max_order==4:
        group_type="C4 x C2"
    elif not abelian and max_order==4 and order2==5:
        group_type="D8 (dihedral group of order 8)"
    elif not abelian and max_order==4 and order2==1:
        group_type="Q8 (quaternion group)"
    else:
        group_type="unclassified order-8 group; inspect multiplication table"

    kernel=[i for i,m in enumerate(matrices)
            if m==((1,0),(0,1))]
    image=sorted(set(matrices))
    kernel_orders=sorted(orders[i] for i in kernel)
    kernel_generator=next(i for i in kernel if orders[i]==4)
    kernel_generator_inverse=multiplication[multiplication[multiplication[kernel_generator][kernel_generator]][kernel_generator]][identity_index]
    reflection=next(
        s for s in range(8)
        if s not in kernel and orders[s]==2
        and multiplication[multiplication[s][kernel_generator]][s]
            == kernel_generator_inverse
    )
    kernel_abelian=all(multiplication[i][j]==multiplication[j][i]
                       for i in kernel for j in kernel)
    kernel_order2=sum(o==2 for o in kernel_orders)
    if len(kernel)==4 and kernel_abelian and kernel_order2==3:
        kernel_type="C2 x C2"
    elif len(kernel)==4 and max(kernel_orders)==4:
        kernel_type="C4"
    else:
        kernel_type="other; inspect restricted multiplication"

    # The action homomorphism on H1 has image {I,-I}; verify it respects products.
    matrix_index={m:k for k,m in enumerate(image)}
    for i in range(8):
        for j in range(8):
            product=multiplication[i][j]
            scalar_i=matrices[i][0][0]
            scalar_j=matrices[j][0][0]
            assert matrices[i][0][1]==matrices[i][1][0]==0
            assert matrices[i][0][0]==matrices[i][1][1]
            assert matrices[product][0][0]==scalar_i*scalar_j

    payload={
      "stage":298,
      "status":"automorphism_group_and_peripheral_kernel_computed",
      "group":{
        "order":8,"is_abelian":abelian,"element_orders":orders,
        "number_of_order_two_elements":order2,
        "maximum_element_order":max_order,
        "identified_group":group_type,
        "identity_index":identity_index,
        "multiplication_table":multiplication,
      },
      "peripheral_action":{
        "image_matrices":[[list(row) for row in m] for m in image],
        "kernel_indices":kernel,
        "kernel_order":len(kernel),
        "kernel_element_orders":kernel_orders,
        "kernel_is_abelian":kernel_abelian,
        "kernel_group_type":kernel_type,
        "crossing_cusp_swap_count":sum(swaps),
        "homomorphism_verified":True,
      },
      "limits":[
        "The group is the combinatorial automorphism group of the specified face-pairing complex.",
        "The H1 action is on the distinguished strand cusp in the ordered basis (mu_s,lambda_s).",
        "No marked identification with Meilhan's m1,m2,m3 is inferred.",
        "No claim about all topological or hyperbolic isometries is made."
      ],
      "verifier":"scripts/borromean_semisimplicial_automorphism_group.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_automorphism_group_stage298.json").write_text(
      json.dumps(payload,indent=2)+"\n",encoding="utf-8")

    print("Automorphism group order:",len(maps))
    print("Group type:",group_type)
    print("Element orders:",orders)
    print("Abelian:",abelian)
    print("Peripheral action image:",image)
    print("Kernel order:",len(kernel),"type:",kernel_type,
          "element orders:",kernel_orders)
    print("Peripheral-kernel indices:",kernel)
    print("Dihedral generators (rotation, reflection):",kernel_generator,reflection)
    print("Presentation: r^4=1, s^2=1, srs=r^-1")
    print("Crossing-cusp swap elements:",sum(swaps))
    print("Peripheral action is a group homomorphism: PASS")


if __name__=="__main__":
    main()
