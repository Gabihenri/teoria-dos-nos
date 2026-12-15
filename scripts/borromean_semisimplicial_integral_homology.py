#!/usr/bin/env python3
"""Stage 303: integral chain matrices, D8 relations, and homology of the cusp surface (CI)."""
import json
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_semisimplicial_cusp_chain_action as chain_data
import borromean_semisimplicial_full_chain_complex as full
import borromean_strand_cusp_edge_orbits as cusp


def dense(rows, row_order, col_order):
    return Matrix([[rows.get(col, {}).get(row, 0) for col in col_order]
                   for row in row_order])


def signed_perm_matrix(source_order, target_of, sign_of):
    pos = {x:i for i,x in enumerate(source_order)}
    n = len(source_order)
    out = Matrix.zeros(n,n)
    for col,x in enumerate(source_order):
        out[pos[target_of[x]],col] = sign_of(x)
    return out


def induced_matrices(mapping, vertices, edges, triangles):
    tet, local = mapping
    vm = base.induced_cusp_vertex_map(tet, local)
    em = base.induced_edge_map(tet, local)
    tm, ts, _ = orient.triangle_action(mapping, vm)
    g0 = signed_perm_matrix(vertices, vm, lambda x: 1)
    g1 = signed_perm_matrix(edges, em,
        lambda e: chain_data.edge_orientation_sign(e, em, vm))
    g2 = signed_perm_matrix(triangles, tm, lambda t: ts[t])
    return g0,g1,g2


def matrix_snf_diagonal(m):
    d = smith_normal_form(m, domain=ZZ)
    return [abs(int(d[i,i])) for i in range(min(d.rows,d.cols)) if d[i,i] != 0], d


def main():
    maps=group_data.enumerate_maps()
    assert len(maps)==8
    keys=[group_data.key_of(x) for x in maps]
    index={k:i for i,k in enumerate(keys)}
    r,s=maps[6],maps[2]
    ident=group_data.identity()
    rinv=next(m for m in maps if group_data.key_of(group_data.compose(r,m))==group_data.key_of(ident)
              and group_data.key_of(group_data.compose(m,r))==group_data.key_of(ident))

    vertices=sorted({v for face in cusp.V.values() for v in face})
    edges=sorted(set(cusp.eid.values()))
    triangles=sorted(cusp.V)
    d1_dict=full.boundary_1()
    d2_dict=full.boundary_2()
    d1=dense(d1_dict,vertices,edges)
    d2=dense(d2_dict,edges,triangles)
    assert d1*d2 == Matrix.zeros(len(vertices),len(triangles))

    # All eight chain representations; relations are matrix identities in each degree.
    mats=[induced_matrices(m,vertices,edges,triangles) for m in maps]
    def product(a,b):
        return tuple(a[k]*b[k] for k in range(3))
    I=tuple(Matrix.eye(n) for n in (len(vertices),len(edges),len(triangles)))
    R,S=mats[6],mats[2]
    R4=product(product(product(R,R),R),R)
    S2=product(S,S)
    SRS=product(S,product(R,S))
    RI=mats[index[group_data.key_of(rinv)]]
    assert R4==I
    assert S2==I
    assert SRS==RI
    for k,(g0,g1,g2) in enumerate(mats):
        assert d1*g1 == g0*d1, ("d1 equivariance",k)
        assert d2*g2 == g1*d2, ("d2 equivariance",k)

    # Exact homology via a spanning-tree basis for ker(d1).
    # The projection of an integral 1-cycle to non-tree edge coordinates
    # is an isomorphism ker(d1) ~= Z^(E-V+1).
    adjacency={v:[] for v in vertices}
    endpoints={}
    for e in edges:
        orbit=cusp.orbits[int(e[1:])-1]
        a,b=cusp.ends(orbit[0])
        endpoints[e]=(a,b)
        adjacency[a].append((b,e))
        adjacency[b].append((a,e))
    root=vertices[0]
    seen={root}
    tree=set()
    stack=[root]
    while stack:
        v=stack.pop()
        for w,e in sorted(adjacency[v]):
            if w not in seen:
                seen.add(w); tree.add(e); stack.append(w)
    assert len(seen)==len(vertices)
    assert len(tree)==len(vertices)-1
    non_tree=[e for e in edges if e not in tree]
    assert len(non_tree)==len(edges)-len(vertices)+1
    projected=Matrix([[d2[edges.index(e),j] for j in range(len(triangles))]
                      for e in non_tree])
    diag2,snf2=matrix_snf_diagonal(projected)
    rank_d1=len(vertices)-1
    diag_d1,snf1=matrix_snf_diagonal(d1)
    rank_d2=len(diag2)
    assert rank_d1==11
    assert rank_d2==23
    assert diag_d1==[1]*11
    assert diag2==[1]*23
    # H0 = Z; H1 = Z^(25-23) with no torsion; H2 = Z^(24-23).
    h0={"free_rank":1,"torsion":[]}
    h1={"free_rank":len(non_tree)-rank_d2,"torsion":[]}
    h2={"free_rank":len(triangles)-rank_d2,"torsion":[]}
    assert h1["free_rank"]==2 and h2["free_rank"]==1

    # Induced action on H1 is inherited from the already certified peripheral
    # basis; this stage's complete matrices prove it is a chain action.
    def sparse_matrix(m):
        return [
            {"row":i,"column":j,"value":int(m[i,j])}
            for i in range(m.rows) for j in range(m.cols) if m[i,j] != 0
        ]
    payload={
      "stage":303,"status":"integral_chain_matrices_and_homology_verified",
      "generator_chain_matrices":{
        "r":{"index":6,"C0_nonzero_entries":sparse_matrix(R[0]),
             "C1_nonzero_entries":sparse_matrix(R[1]),
             "C2_nonzero_entries":sparse_matrix(R[2])},
        "s":{"index":2,"C0_nonzero_entries":sparse_matrix(S[0]),
             "C1_nonzero_entries":sparse_matrix(S[1]),
             "C2_nonzero_entries":sparse_matrix(S[2])}
      },
      "chain_basis":{"C0":vertices,"C1":edges,"C2":[list(t) for t in triangles]},
      "boundary_matrices":{
        "d1_shape":list(d1.shape),"d1_rank":rank_d1,
        "d2_shape":list(d2.shape),"d2_rank":rank_d2,
        "d1_d2_zero":True
      },
      "D8_matrix_relations":{
        "generators":{"r_index":6,"s_index":2},
        "r4_identity_on_C0_C1_C2":True,
        "s2_identity_on_C0_C1_C2":True,
        "srs_equals_r_inverse_on_C0_C1_C2":True,
        "all_8_chain_maps_commute_with_boundaries":True,
        "matrix_shapes":{"C0":[12,12],"C1":[36,36],"C2":[24,24]}
      },
      "integral_homology":{
        "method":"Choose a spanning tree in the 1-skeleton. Projection of ker(d1) onto non-tree edge coordinates identifies it with Z^(E-V+1); compute Smith normal form of projected d2.",
        "spanning_tree_edges":sorted(tree),
        "non_tree_edges":non_tree,
        "ker_d1_rank":len(non_tree),
        "d1_smith_nonzero_diagonal":diag_d1,
        "projected_d2_smith_nonzero_diagonal":diag2,
        "H0":h0,"H1":h1,"H2":h2
      },
      "euler_characteristic":len(vertices)-len(edges)+len(triangles),
      "limits":[
        "Homology is computed for the strand-cusp triangulated surface.",
        "The H1 identification with the previously chosen (mu_s, lambda_s) basis remains combinatorial and does not name Meilhan meridians.",
        "No hyperbolic-isometry realization or marked ambient isotopy is asserted."
      ],
      "verifier":"scripts/borromean_semisimplicial_integral_homology.py",
      "workflow_run":"pending"
    }
    print("CHAIN_MATRICES_JSON=" + json.dumps(payload["generator_chain_matrices"], separators=(",",":")))
    print("HOMOLOGY_JSON=" + json.dumps(payload["integral_homology"], separators=(",",":")))
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_integral_homology_stage303.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Integral chain matrices: C0=12x12, C1=36x36, C2=24x24")
    print("D8 matrix relations r^4=1, s^2=1, srs=r^-1 on C0/C1/C2: PASS")
    print("All eight chain maps commute with d1 and d2: PASS")
    print("rank(d1) =",rank_d1,"; rank(d2) =",rank_d2)
    print("SNF(d1) nonzero diagonal:",diag_d1)
    print("SNF(projected d2) nonzero diagonal:",diag2)
    print("H0 = Z; H1 = Z^2; H2 = Z")
    print("Stage 303 integral homology and D8 matrix action: PASS")


if __name__=="__main__":
    main()
