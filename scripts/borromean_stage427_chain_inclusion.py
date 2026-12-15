#!/usr/bin/env python3
"""Stage 427: explicit chain-level inclusion of the boundary subcomplex.

The boundary is extracted as a sub-semisimplicial complex of the compact-core
quotient. Inclusion is represented by the literal inclusion of simplex-orbit
generators in each degree. We verify closure under faces and the chain-map
identity d_M i = i d_boundary over Z. No H1 map is computed here.
"""
from collections import defaultdict
import json
from pathlib import Path
import borromean_semisimplicial_core as core

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage427_chain_inclusion.json"

def in_truncation_face(cell,tet,u):
    if cell[0]!=tet:return False
    if cell[1]=="v":return cell[2]==u
    if cell[1]=="s":return cell[2]==u
    if cell[1]=="T":return cell[2]==u
    return False

def boundary_set(groups):
    out=set()
    for root,g in groups.items():
        flag=g[0];tet=flag[0][0]
        if any(all(in_truncation_face(c,tet,u) for c in flag) for u in range(4)):
            out.add(root)
    return out

def main():
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,bounds=core.boundary_matrices(groups,root_of)
    bnd=boundary_set(groups)
    core_by_dim={d:list(simplices[d]) for d in range(4)}
    boundary_by_dim={d:sorted(r for r in bnd if len(groups[r][0])==d+1) for d in range(3)}
    expected={0:96,1:288,2:192}
    assert {d:len(boundary_by_dim[d]) for d in range(3)}==expected
    maps={}
    for d in range(3):
        core_index={r:i for i,r in enumerate(core_by_dim[d])}
        maps[d]=[core_index[r] for r in boundary_by_dim[d]]
        assert len(set(maps[d]))==len(maps[d])
    chain_checks=[]
    for d in (1,2):
        boundary_index={r:i for i,r in enumerate(boundary_by_dim[d-1])}
        core_index={r:i for i,r in enumerate(core_by_dim[d-1])}
        for j,r in enumerate(boundary_by_dim[d]):
            flag=groups[r][0]
            local=defaultdict(int)
            global_=defaultdict(int)
            for i in range(d+1):
                face=root_of[flag[:i]+flag[i+1:]]
                coeff=(-1)**i
                assert face in bnd,(d,r,face)
                local[boundary_index[face]]+=coeff
                global_[core_index[face]]+=coeff
            pushed=defaultdict(int)
            for k,coeff in local.items():
                pushed[maps[d-1][k]]+=coeff
            assert {k:v for k,v in pushed.items() if v}=={k:v for k,v in global_.items() if v}
        chain_checks.append({"degree":d,"boundary_generators":len(boundary_by_dim[d]),"face_closure":True,"d_core_after_inclusion_equals_inclusion_after_d_boundary":True})
    # Degree-zero inclusion is checked as injective basis selection.
    payload={
      "stage":427,
      "status":"chain_level_boundary_inclusion_verified",
      "method":"Use the same quotient simplex-orbit generators for the boundary and compact core; encode each inclusion as an injective index map and verify all boundary faces remain in the boundary and the chain-map identity over Z.",
      "compact_core_cell_counts":{str(d):len(core_by_dim[d]) for d in range(4)},
      "boundary_cell_counts":{str(d):len(boundary_by_dim[d]) for d in range(3)},
      "inclusion_index_maps":{str(d):maps[d] for d in range(3)},
      "checks":{"injections_in_each_degree":True,"boundary_closed_under_faces":True,"chain_map_identities":chain_checks},
      "interpretation":"The boundary subcomplex inclusion into the compact-core semisimplicial chain complex is now explicit at chain level. Since the same simplex-orbit generators are used on both sides, the inclusion matrices are sparse basis inclusions, not inferred geometric correspondences.",
      "limitations":["This does not compute the induced map H1(boundary component;Z)->H1(compact core;Z).","No integral Smith normal form or explicit cycle-coordinate reduction in the compact core is performed.","The three combinatorial boundary components are not yet matched to the separately reconstructed cusp-link labels.","No meridian, preferred longitude, or based peripheral path is identified."],
      "verifier":"scripts/borromean_stage427_chain_inclusion.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("Boundary cells:",expected)
    print("Compact core cells:",payload["compact_core_cell_counts"])
    for x in chain_checks:print("d",x["degree"],"chain inclusion identity — PASS")
    print("Stage 427: PASS")

if __name__=="__main__":main()
