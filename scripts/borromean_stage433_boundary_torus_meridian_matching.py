#!/usr/bin/env python3
"""Stage 433: identify combinatorial boundary tori by their meridian homology.

Reconstruct the exact based edge loops g68, g665, g668 from the certified
semisimplicial pi1 spanning tree, express them in the Stage 431 integral
H1(core) coordinates, transport to the Wirtinger meridian basis via the
Stage 329 Nielsen map, and compare each boundary inclusion image line with
the three meridian lines. No geometric isotopy is inferred.
"""
from collections import defaultdict
import importlib.util
import json
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT=Path(__file__).resolve().parents[1]
PI1=ROOT/"certificados/borromean_semisimplicial_pi1_presentation.json"
STAGE329=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
STAGE431=ROOT/"certificados/borromean_stage431_integral_boundary_h1_maps.json"
OUT=ROOT/"certificados/borromean_stage433_boundary_torus_meridian_matching.json"

def add(chain,e,c):
    chain[e]=chain.get(e,0)+int(c)
    if chain[e]==0:del chain[e]

def tree_path(base,target,parent):
    """Oriented list (edge,sign) along base -> target."""
    ancestors={}
    x=target
    while x!=base:
        p,e=parent[x]
        ancestors[x]=(p,e)
        x=p
    path=[];x=target
    while x!=base:
        p,e=ancestors[x]
        path.append((e,1))
        x=p
    return list(reversed(path))

def based_generator_chain(name,pi1,edge_by_repr,parent):
    row=next(x for x in pi1["generators"] if x["name"]==name)
    edge=edge_by_repr[row["edge"]]
    source,target=[edge_by_repr.get(x,x) for x in []] if False else row["oriented_endpoints"]
    # Endpoint labels are repr strings of quotient vertices, not edge IDs.
    # Reconstruct from the representative edge's ordered endpoints below.
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    flag=groups[edge][0]
    source=root_of[(flag[0],)]
    target=root_of[(flag[1],)]
    base=pi1["basepoint"]
    chain=defaultdict(int)
    for e,sgn in tree_path(base,repr(source),parent):
        add(chain,edge_by_repr[e],sgn)
    add(chain,edge,1)
    for e,sgn in reversed(tree_path(base,repr(target),parent)):
        add(chain,edge_by_repr[e],-sgn)
    return {e:c for e,c in chain.items() if c}

def main():
    if not PI1.exists():
        pi1_script=ROOT/"scripts/borromean_semisimplicial_pi1.py"
        spec=importlib.util.spec_from_file_location("semisimplicial_pi1",pi1_script)
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.main()
    pi1=json.loads(PI1.read_text())
    wcert=json.loads(STAGE329.read_text())
    c431=json.loads(STAGE431.read_text())
    assert c431["status"]=="verified_integral_boundary_h1_maps_on_presentations"
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,_=core.boundary_matrices(groups,root_of)
    vertices=sorted(simplices[0]);edges=sorted(simplices[1]);faces=sorted(simplices[2])
    edge_by_repr={repr(e):e for e in edges}
    global_ends={}
    for e in edges:
        flag=groups[e][0]
        global_ends[e]=(root_of[flag[:1]],root_of[flag[1:]])
    gchords,gcycles,gtree=stage431.graph_cycles(vertices,edges,global_ends)
    assert len(gchords)==673
    gindex={e:i for i,e in enumerate(gchords)}
    global_rel=stage431.face_relations(faces,groups,root_of,gindex)
    A=stage431.sparse_matrix_from_columns(len(gchords),global_rel)
    C,H,denom=stage431.integer_left_kernel_coordinate_map(A)

    parent={}
    for item in pi1["spanning_tree"]:
        child=item["child"]
        parent[child]=(item["parent"],item["edge"])
    assert len(parent)==len(vertices)-1
    assert pi1["counts"]["generators"]==673

    loops={name:based_generator_chain(name,pi1,edge_by_repr,parent)
           for name in ("g68","g665","g668")}
    def core_h1_vector(chain):
        v=sp.zeros(len(gchords),1)
        for e,c in chain.items():
            if e in gindex:v[gindex[e]]=c
        image=C*v
        assert all(x.q==1 for x in image)
        return [int(x) for x in image]
    gvec={name:core_h1_vector(chain) for name,chain in loops.items()}

    # Stage 329: g68 -> m1-m2, g665 -> m1, g668 -> -m3.
    m1=sp.Matrix(gvec["g665"])
    m2=m1-sp.Matrix(gvec["g68"])
    m3=-sp.Matrix(gvec["g668"])
    meridian_columns=sp.Matrix.hstack(m1,m2,m3)
    assert abs(int(meridian_columns.det()))==1,meridian_columns
    inv=meridian_columns.inv()
    assert all(x.q==1 for x in inv)

    boundary=[]
    for row in c431["components"]:
        v=sp.Matrix(row["map_checks"]["image_lattice_basis"])
        coords=inv*v
        assert all(x.q==1 for x in coords)
        coords=[int(x) for x in coords]
        nonzero=[i for i,x in enumerate(coords) if x]
        assert len(nonzero)==1,(row["boundary_component"],coords)
        idx=nonzero[0]
        assert abs(coords[idx])==1,(row["boundary_component"],coords)
        boundary.append({
          "boundary_component":row["boundary_component"],
          "image_generator_in_stage431_basis":[int(x) for x in v],
          "image_generator_in_wirtinger_meridian_basis":coords,
          "matched_meridian":f"m{idx+1}",
          "orientation_sign":coords[idx],
          "matching_is_exact_unit_multiple":True
        })
    assert sorted(x["matched_meridian"] for x in boundary)==["m1","m2","m3"]
    payload={
      "stage":433,"status":"verified_boundary_tori_matched_to_wirtinger_meridian_lines",
      "source_certificates":[str(PI1.relative_to(ROOT)),str(STAGE329.relative_to(ROOT)),str(STAGE431.relative_to(ROOT))],
      "semisimplicial_generator_h1_coordinates":gvec,
      "wirtinger_meridian_columns_in_stage431_basis":{
        "m1":[int(x) for x in m1],"m2":[int(x) for x in m2],"m3":[int(x) for x in m3]},
      "meridian_basis_determinant":int(meridian_columns.det()),
      "boundary_component_matches":boundary,
      "checks":{"three_based_loops_reconstructed":True,"meridian_basis_is_unimodular":True,
        "each_boundary_image_is_exactly_one_meridian_line":True,
        "bijection_between_three_boundary_tori_and_three_meridians":True},
      "interpretation":"The three combinatorial boundary tori are now matched algebraically to the three named Wirtinger meridian directions by an exact unimodular change of H1 coordinates. This identifies which boundary inclusion image line corresponds to each meridian.",
      "limitations":["This is a chain-level/algebraic homology matching, not an ambient homeomorphism or isotopy.","The primitive kernel cycles from Stage 432 are therefore associated to the corresponding meridian lines, but a fully geometric based peripheral marking and an explicit diagram-to-triangulation isotopy remain unconstructed.","No claim beyond the marked Wirtinger presentation is made about geometric paths between basepoints."]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("Semisimplicial loops mapped into H1(core):",gvec)
    print("Meridian basis determinant:",int(meridian_columns.det()))
    for item in boundary:print("Boundary component",item["boundary_component"],"matches",item["matched_meridian"],"sign",item["orientation_sign"])
    print("Stage 433: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":main()
