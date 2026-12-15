#!/usr/bin/env python3
"""Stage 509: recompute the Borromean triple Massey restriction in a second tree gauge.

The alternate gauge is obtained by a reverse-order Kruskal spanning tree.
Each original integral meridian cocycle is changed by an explicit integral
coboundary so that it vanishes on the new tree. We then recompute P12, P23,
the AW Massey representative, and its ambient-oriented boundary evaluations.
"""
from collections import defaultdict, deque
from pathlib import Path
import hashlib, json
import sympy as sp
from sympy import Matrix, SparseMatrix
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT=Path(__file__).resolve().parents[1]
C433=ROOT/"certificados/borromean_stage433_boundary_torus_meridian_matching.json"
C437=ROOT/"certificados/borromean_stage437_ambient_induced_boundary_orientations.json"
C508=ROOT/"certificados/borromean_stage508_oriented_massey_boundary_restriction.json"
OUT=ROOT/"certificados/borromean_stage509_alternate_tree_gauge_massey.json"

def sha_obj(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def alternate_tree(vertices,edges,edge_ends):
    # Reverse the canonical edge order, retaining the same orientation on edges.
    parent={v:v for v in vertices}
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    tree=[]
    for e in reversed(edges):
        a,b=edge_ends[e];ra,rb=find(a),find(b)
        if ra!=rb:
            parent[rb]=ra;tree.append(e)
    assert len(tree)==len(vertices)-1
    return tree

def tree_potential(vertices,tree,edge_ends,cochain):
    adj=defaultdict(list)
    for e in tree:
        a,b=edge_ends[e]
        adj[a].append((b,e,1))
        adj[b].append((a,e,-1))
    potential={}
    for root in sorted(vertices):
        if root in potential: continue
        potential[root]=0
        queue=deque([root])
        while queue:
            x=queue.popleft()
            for y,e,sign in sorted(adj[x],key=lambda z:(z[0],z[1])):
                if y in potential: continue
                potential[y]=potential[x]+sign*cochain[e]
                queue.append(y)
    assert len(potential)==len(vertices)
    return potential

def main():
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,boundaries=core.boundary_matrices(groups,root_of)
    vertices,edges,faces,tetrahedra=(sorted(simplices[d]) for d in range(4))
    assert (len(vertices),len(edges),len(faces),len(tetrahedra))==(128,800,1248,576)
    edge_ends={}
    for e in edges:
        flag=groups[e][0]
        edge_ends[e]=(root_of[flag[:1]],root_of[flag[1:]])

    # Reconstruct the canonical H1 coordinate map used in Stage 506.
    old_chords,old_cycles,old_tree=stage431.graph_cycles(vertices,edges,edge_ends)
    old_index={e:i for i,e in enumerate(old_chords)}
    relations=stage431.face_relations(faces,groups,root_of,old_index)
    relation_matrix=stage431.sparse_matrix_from_columns(len(old_chords),relations)
    C,H,denominator=stage431.integer_left_kernel_coordinate_map(relation_matrix)
    assert denominator==1 and C.shape==(3,673)

    c433=json.loads(C433.read_text(encoding="utf-8"))
    meridian_columns=sp.Matrix.hstack(*[
        sp.Matrix(c433["wirtinger_meridian_columns_in_stage431_basis"][f"m{i}"])
        for i in (1,2,3)
    ])
    assert abs(int(meridian_columns.det()))==1
    dual=meridian_columns.inv()
    assert all(x.q==1 for x in dual)

    # Original Stage506 tree-gauge cocycles.
    old_tree_set=set(old_tree)
    original={}
    for i in (1,2,3):
        row=dual.row(i-1)*C
        u={e:(0 if e in old_tree_set else int(row[0,old_index[e]])) for e in edges}
        for face in faces:
            assert sum(k*u[e] for e,k in boundaries[2][face].items())==0
        original[f"u{i}"]=u

    # Build a genuinely different spanning tree and gauge-transform all classes.
    new_tree=alternate_tree(vertices,edges,edge_ends)
    assert set(new_tree)!=old_tree_set
    new_tree_set=set(new_tree)
    transformed={}
    potentials={}
    for i in (1,2,3):
        f=tree_potential(vertices,new_tree,edge_ends,original[f"u{i}"])
        potentials[f"f{i}"]=f
        u={}
        for e,(a,b) in edge_ends.items():
            u[e]=original[f"u{i}"][e]-(f[b]-f[a])
        assert all(u[e]==0 for e in new_tree)
        for face in faces:
            assert sum(k*u[e] for e,k in boundaries[2][face].items())==0
        # Explicitly verify u_new = u_old - delta f on all 800 edges.
        assert all(u[e]==original[f"u{i}"][e]-(f[edge_ends[e][1]]-f[edge_ends[e][0]]) for e in edges)
        transformed[f"u{i}"]=u

    # Build AW coboundary matrix C^1 -> C^2.
    edge_index={e:j for j,e in enumerate(edges)}
    face_index={f:i for i,f in enumerate(faces)}
    entries={}
    for face in faces:
        for e,k in boundaries[2][face].items():
            entries[(face_index[face],edge_index[e])]=int(k)
    delta1=SparseMatrix(len(faces),len(edges),entries)

    def aw(left,right):
        values={}
        for face in faces:
            flag=groups[face][0]
            front=root_of[flag[:2]]
            back=root_of[flag[1:]]
            values[face]=int(left[front])*int(right[back])
        return values

    primitives={}
    products={}
    for label,left,right in [("P12","u1","u2"),("P23","u2","u3")]:
        cup=aw(transformed[left],transformed[right])
        rhs=Matrix([cup[f] for f in faces])
        solution,parameters=delta1.gauss_jordan_solve(rhs)
        if parameters.rows:
            solution=solution.subs({p:0 for p in parameters})
        denominator=1
        for x in solution:
            denominator=sp.ilcm(denominator,int(x.q))
        assert denominator==1,(label,denominator)
        assert delta1*solution==rhs
        p={e:int(solution[edge_index[e]]) for e in edges}
        primitives[label]=p
        products[label]={
            "nonzero_triangle_coefficients":sum(v!=0 for v in cup.values()),
            "primitive_denominator":int(denominator),
            "primitive_sha256":hashlib.sha256("\\n".join(str(p[e]) for e in edges).encode()).hexdigest(),
            "cup_sparse_sha256":sha_obj({str(f):v for f,v in cup.items() if v})
        }

    # Massey representative with the same convention as Stage507.
    term1=aw(transformed["u1"],primitives["P23"])
    term2=aw(primitives["P12"],transformed["u3"])
    M={f:term1[f]+term2[f] for f in faces}
    for tet in tetrahedra:
        assert sum(k*M[f] for f,k in boundaries[3][tet].items())==0,(tet,"M not closed")

    c437=json.loads(C437.read_text(encoding="utf-8"))
    ambient_evals=[]
    boundary_rows=[]
    for comp in c437["components"]:
        cid=int(comp["boundary_component"])
        terms=[(int(f),int(s)) for f,s in comp["induced_boundary_fundamental_cycle_terms"]]
        value=sum(M[f]*s for f,s in terms)
        ambient_evals.append(value)
        boundary_rows.append({
            "boundary_component":cid,
            "matched_meridian":comp["matched_wirtinger_meridian"],
            "ambient_evaluation":int(value),
            "fundamental_cycle_terms":len(terms)
        })
    assert ambient_evals==[0,1,-1],ambient_evals
    meridian_order=[ambient_evals[1],ambient_evals[0],ambient_evals[2]]
    assert meridian_order==[1,0,-1]

    payload={
      "stage":509,
      "status":"verified_alternate_spanning_tree_gauge_massey_invariance",
      "gauge":{
        "method":"reverse-order Kruskal spanning tree on the same globally oriented edge set",
        "canonical_tree_edges":len(old_tree),
        "alternate_tree_edges":len(new_tree),
        "trees_are_distinct":True,
        "canonical_tree_sha256":hashlib.sha256("\\n".join(map(str,old_tree)).encode()).hexdigest(),
        "alternate_tree_sha256":hashlib.sha256("\\n".join(map(str,new_tree)).encode()).hexdigest(),
        "integral_vertex_potentials_sha256":{k:sha_obj({str(v):x for v,x in f.items()}) for k,f in potentials.items()},
        "cochain_relation":"u_i_alt = u_i_canonical - delta(f_i)"
      },
      "model":{"vertices":128,"edges":800,"triangles":1248,"tetrahedra":576},
      "cocycles":{
        f"u{i}":{
          "nonzero_edges":sum(v!=0 for v in transformed[f"u{i}"].values()),
          "vanishes_on_all_alternate_tree_edges":all(transformed[f"u{i}"][e]==0 for e in new_tree)
        } for i in (1,2,3)
      },
      "products_and_primitives":products,
      "massey":{
        "convention":"u1 cup P23 + P12 cup u3",
        "nonzero_triangle_coefficients":sum(v!=0 for v in M.values()),
        "sparse_coefficients_sha256":sha_obj({str(f):v for f,v in M.items() if v}),
        "closed_on_all_576_tetrahedra":True
      },
      "ambient_boundary_order":["boundary 1 (m2)","boundary 2 (m1)","boundary 3 (m3)"],
      "ambient_boundary_evaluation_vector":ambient_evals,
      "wirtinger_meridian_order":["m1","m2","m3"],
      "fully_oriented_meridian_evaluation_vector":meridian_order,
      "boundary_evaluations":boundary_rows,
      "comparison_with_stage508":{
        "stage508_vector":[1,0,-1],
        "alternate_gauge_vector":meridian_order,
        "vectors_identical":meridian_order==[1,0,-1],
        "interpretation":"The cochain representatives and primitive choices may differ, but the oriented boundary restriction is unchanged."
      },
      "checks":{
        "alternate_tree_is_distinct":True,
        "all_three_gauge_changes_are_integral_coboundaries":True,
        "all_three_new_cocycles_are_closed":True,
        "new_cocycles_vanish_on_alternate_tree":True,
        "P12_and_P23_integral_exact_primitives":True,
        "Massey_representative_closed":True,
        "ambient_boundary_vector_exactly_0_1_minus1":True,
        "meridian_vector_exactly_1_0_minus1":True
      },
      "limitations":[
        "This is a second spanning-tree gauge on the same semisimplicial compact core, not an independent triangulation.",
        "The exact cochain representative and primitive hashes are gauge-dependent; only the evaluated cohomology class is compared.",
        "No ambient isotopy to a separately drawn link diagram is constructed."
      ],
      "verifier":"scripts/borromean_stage509_alternate_tree_gauge_massey.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print("Distinct spanning trees:",len(old_tree),len(new_tree),"PASS")
    print("Integral gauge transformations u_alt=u-delta(f): PASS")
    print("Three alternate-gauge cocycles closed and tree-zero: PASS")
    print("P12/P23 exact integral primitives: PASS")
    print("Massey cocycle closed on 576 tetrahedra: PASS")
    print("Ambient boundary vector:",ambient_evals)
    print("Wirtinger meridian vector:",meridian_order)
    print("Stage 509: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":
    main()
