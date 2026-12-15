#!/usr/bin/env python3
"""Stage 438: express all three integral peripheral bases as based pi1 words.

Each Stage 434 boundary 1-cycle is decomposed in the fundamental-cycle basis
of that boundary torus graph. The corresponding product of based edge loops
is then transported to the common compact-core basepoint using the same
deterministic spanning tree and generator ordering as Stage 311/semisimplicial
pi1. Because each boundary component is already certified to be a torus,
H1(T;Z) -> pi1(T) is the canonical isomorphism, so the cycle class determines
the peripheral element. No Wirtinger identification is inferred here.
"""
import json
from collections import defaultdict, deque
from pathlib import Path
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431
import borromean_strand_cusp_edge_orbits as cusp

ROOT=Path(__file__).resolve().parents[1]
C434=ROOT/"certificados/borromean_stage434_integral_peripheral_bases.json"
C435=ROOT/"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json"
C437=ROOT/"certificados/borromean_stage437_ambient_induced_boundary_orientations.json"
OUT=ROOT/"certificados/borromean_stage438_based_peripheral_words_all_tori.json"

def key(x): return repr(x)

def reduce_word(word):
    out=[]
    for letter in word:
        if out and out[-1][0]==letter[0] and out[-1][1]==-letter[1]:out.pop()
        else:out.append(letter)
    return out

def inverse_word(word): return [(g,-s) for g,s in reversed(word)]

def oriented_sign(edge_ends,edge,a,b):
    x,y=edge_ends[edge]
    if (a,b)==(x,y):return 1
    if (a,b)==(y,x):return -1
    raise AssertionError(("edge endpoint mismatch",edge,a,b,x,y))

def bfs_tree(vertices,edges,edge_ends,basepoint):
    adj=defaultdict(list)
    for e in edges:
        a,b=edge_ends[e]
        adj[a].append((b,e));adj[b].append((a,e))
    parent={basepoint:None};parent_edge={};queue=deque([basepoint])
    while queue:
        x=queue.popleft()
        for y,e in sorted(adj[x],key=lambda z:(key(z[0]),key(z[1]))):
            if y not in parent:
                parent[y]=x;parent_edge[y]=e;queue.append(y)
    assert set(parent)==set(vertices),(len(parent),len(vertices))
    tree=set(parent_edge.values())
    return parent,parent_edge,tree,adj

def path_from_base(v,parent,parent_edge):
    out=[];x=v
    while parent[x] is not None:
        p=parent[x];out.append((parent_edge[x],p,x));x=p
    return list(reversed(out))

def fundamental_cycle(chord,edge_ends,parent,parent_edge):
    a,b=edge_ends[chord]
    chain={chord:1}
    # path from b to a in the tree, closing chord a -> b.
    pa=path_from_base(a,parent,parent_edge)
    pb=path_from_base(b,parent,parent_edge)
    for e,x,y in pa: chain[e]=chain.get(e,0)+oriented_sign(edge_ends,e,x,y)
    for e,x,y in pb: chain[e]=chain.get(e,0)-oriented_sign(edge_ends,e,x,y)
    return {e:c for e,c in chain.items() if c}

def global_pi1_data(groups,root_of):
    vertices=sorted((r for r,g in groups.items() if len(g[0])==1),key=key)
    edges=sorted((r for r,g in groups.items() if len(g[0])==2),key=key)
    ends={}
    for e in edges:
        flag=groups[e][0];ends[e]=(root_of[flag[:1]],root_of[flag[1:]])
        for occurrence in groups[e]:
            assert (root_of[occurrence[:1]],root_of[occurrence[1:]])==ends[e]
    triangle=(3,1);labels=cusp.labels(triangle);gv=cusp.V[triangle]
    local_label=labels[gv.index(0)]
    base=root_of[((triangle[0],"v",triangle[1],local_label),)]
    parent,pedge,tree,adj=bfs_tree(vertices,edges,ends,base)
    chords=[e for e in edges if e not in tree]
    gen={e:f"g{i+1}" for i,e in enumerate(chords)}
    def tree_path(v):return path_from_base(v,parent,pedge)
    def edge_word(e,a,b):
        if e in tree:return []
        x,y=ends[e]
        if (a,b)==(x,y):return [(gen[e],1)]
        if (a,b)==(y,x):return [(gen[e],-1)]
        raise AssertionError((e,a,b,x,y))
    def based_edge_word(e,a,b):
        w=[]
        for te,x,y in tree_path(a):w+=edge_word(te,x,y)
        w+=edge_word(e,a,b)
        for te,x,y in reversed(tree_path(b)):w+=edge_word(te,y,x)
        return reduce_word(w)
    return base,vertices,edges,ends,parent,pedge,tree,chords,gen,based_edge_word

def main():
    c434=json.loads(C434.read_text());c435=json.loads(C435.read_text());c437=json.loads(C437.read_text())
    assert c434["status"]=="verified_integral_meridian_longitude_basis_pairs_up_to_surface_orientation"
    assert c435["status"]=="verified_orientations_of_all_three_boundary_tori"
    assert c437["status"]=="verified_ambient_induced_orientations_on_all_boundary_tori"
    cells,closure=core.build_local_face_posets();flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    base,gverts,gedges,gends,gparent,gpedge,gtree,gchords,ggens,global_edge_word=global_pi1_data(groups,root_of)
    bnd=stage431.boundary_roots(groups);comps=stage431.boundary_components(groups,root_of,bnd)
    results=[]
    for comp in comps:
        c=next(x for x in c434["components"] if x["boundary_component"]==comp["id"])
        orient=next(x for x in c437["components"] if x["boundary_component"]==comp["id"])
        bbase=comp["vertices"][0]
        parent,pedge,tree,adj=bfs_tree(comp["vertices"],comp["edges"],comp["edge_ends"],bbase)
        chords=[e for e in comp["edges"] if e not in tree]
        cycles={e:fundamental_cycle(e,comp["edge_ends"],parent,pedge) for e in chords}
        chain_words={}
        chain_checks={}
        for name,raw in c["edge_chains"].items():
            chain={int(e):int(v) for e,v in raw}
            assert set(chain)<=set(comp["edges"])
            # A cycle has zero integral boundary at every boundary vertex.
            boundary=defaultdict(int)
            for e,coef in chain.items():
                a,b=comp["edge_ends"][e];boundary[a]-=coef;boundary[b]+=coef
            assert all(v==0 for v in boundary.values()),(comp["id"],name,dict(boundary))
            coeffs={e:chain.get(e,0) for e in chords}
            reconstructed=defaultdict(int)
            for chord,coef in coeffs.items():
                for e,v in cycles[chord].items():reconstructed[e]+=coef*v
            reconstructed={e:v for e,v in reconstructed.items() if v}
            assert reconstructed==chain,(comp["id"],name,"fundamental-cycle decomposition mismatch",reconstructed,chain)
            word=[]
            for chord,coef in coeffs.items():
                if not coef:continue
                a,b=comp["edge_ends"][chord]
                loop=[]
                for e,x,y in path_from_base(a,parent,pedge):loop.append((e,x,y))
                loop.append((chord,a,b))
                for e,x,y in reversed(path_from_base(b,parent,pedge)):loop.append((e,y,x))
                loop_word=[]
                for e,x,y in loop:loop_word+=global_edge_word(e,x,y)
                loop_word=reduce_word(loop_word)
                factor=loop_word if coef>0 else inverse_word(loop_word)
                for _ in range(abs(coef)):word+=factor
            word=reduce_word(word)
            chain_words[name]={
              "boundary_graph_basepoint":key(bbase),
              "edge_cycle_support":len(chain),
              "boundary_fundamental_cycle_coefficients":[[e,int(v)] for e,v in coeffs.items() if v],
              "based_word_in_common_core_pi1_generators":word,
              "word_length":len(word),
              "cycle_closed":True,
              "exact_fundamental_cycle_reconstruction":True
            }
            chain_checks[name]=True
        results.append({
          "boundary_component":comp["id"],
          "matched_wirtinger_meridian_line":c["matched_wirtinger_meridian"],
          "common_core_basepoint":key(base),
          "boundary_graph_basepoint":key(bbase),
          "ambient_intersection_meridian_longitude":orient["cup_meridian_longitude_in_ambient_induced_orientation"],
          "peripheral_words":chain_words,
          "checks":{"both_chains_closed":True,"both_chains_reconstructed_exactly":True,
                    "based_loops_use_common_global_pi1_tree":True}
        })
    payload={
      "stage":438,"status":"verified_based_peripheral_words_for_all_three_boundary_tori",
      "common_basepoint":key(base),
      "global_pi1_presentation_basis":{"vertices":len(gverts),"edges":len(gedges),"tree_edges":len(gtree),
        "non_tree_generators":len(gchords),"generator_order":"same deterministic repr-sorted edge order and BFS as scripts/borromean_semisimplicial_pi1.py"},
      "source_certificates":{"stage434":"certificados/borromean_stage434_integral_peripheral_bases.json",
        "stage435":"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json",
        "stage437":"certificados/borromean_stage437_ambient_induced_boundary_orientations.json"},
      "method":"For each torus, decompose each certified integral peripheral 1-cycle exactly in the fundamental graph-cycle basis. Convert each based fundamental cycle to a loop in the global 1-skeleton, then express every oriented edge loop in the common compact-core spanning-tree presentation. Since each boundary component is a certified torus, its pi1 is abelian and the H1 class determines the corresponding based peripheral element after the chosen path-to-basepoint conjugation.",
      "components":results,
      "limitations":["Words are expressed in the 673-generator common semisimplicial pi1 presentation, not yet reduced to the three-generator Wirtinger presentation.","Changing the path from the common basepoint to a boundary torus conjugates its peripheral subgroup; the chosen paths are the deterministic global spanning-tree paths.","The meridian and longitude are the Stage 434 homology basis classes, now lifted to pi1(T) using the torus identification; preferred-longitude word comparison still requires applying the Tietze/Nielsen map and checking the exact component marking.","This is a based algebraic transport in the triangulated compact core, not a constructed ambient isotopy to the external diagram."],
      "verifier":"scripts/borromean_stage438_based_peripheral_words_all_tori.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for x in results:
        print("Boundary",x["boundary_component"],"meridian word length",
          x["peripheral_words"]["meridian_lift"]["word_length"],
          "longitude word length",x["peripheral_words"]["longitude_kernel"]["word_length"],
          "— PASS")
    print("All six peripheral cycles closed and reconstructed exactly in boundary graph bases — PASS")
    print("All loops transported to the common 673-generator pi1 basis — PASS")
    print("Stage 438: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":main()
