#!/usr/bin/env python3
"""Stage 428: induced H1 maps of the three boundary components over finite fields.

Uses graph-cycle coordinates (chords relative to a deterministic spanning
forest) and exact modular linear algebra. Computes H1(T_i; F_p)->H1(M; F_p)
for p=2,3,1000003. This is not yet an integral Smith-normal-form result.
"""
from collections import defaultdict
import json
from pathlib import Path
import borromean_semisimplicial_core as core

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage428_induced_h1_maps_finite_fields.json"
PRIMES=(2,3,1000003)

class DSU:
    def __init__(self,items): self.p={x:x for x in items}
    def find(self,x):
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def add_scaled(a,b,k,p):
    out=dict(a)
    for i,x in b.items():
        y=(out.get(i,0)+k*x)%p
        if y:out[i]=y
        else:out.pop(i,None)
    return out

class Quotient:
    """Build a basis of im(relations), extend to ambient space, reduce classes."""
    def __init__(self,n,relation_columns,p):
        self.n=n;self.p=p;self.pivots={};self.vectors=[];self.image_rank=0
        for col in relation_columns:self._insert(col)
        self.image_rank=len(self.vectors)
        for i in range(n):
            self._insert({i:1})
        assert len(self.vectors)==n,(self.image_rank,len(self.vectors),n)
        self.quotient_dim=n-self.image_rank

    def _reduce(self,vector):
        v={i:x%self.p for i,x in vector.items() if x%self.p}
        coeff={}
        while v:
            pivot=max(v)
            if pivot not in self.pivots:break
            basis,index=self.pivots[pivot]
            factor=v[pivot]
            coeff[index]=(coeff.get(index,0)+factor)%self.p
            v=add_scaled(v,basis,-factor,self.p)
        return v,coeff

    def _insert(self,vector):
        v,_=self._reduce(vector)
        if not v:return False
        pivot=max(v);inv=pow(v[pivot],-1,self.p)
        v={i:x*inv%self.p for i,x in v.items() if x*inv%self.p}
        index=len(self.vectors)
        self.vectors.append(v);self.pivots[pivot]=(v,index)
        return True

    def coordinates(self,vector):
        v,coeff=self._reduce(vector)
        assert not v,("vector not in full ambient span",v)
        return [coeff.get(i,0)%self.p for i in range(self.image_rank,len(self.vectors))]

def boundary_roots(groups):
    out=set()
    for root,g in groups.items():
        flag=g[0];tet=flag[0][0]
        def in_triangle(cell,u):
            if cell[0]!=tet:return False
            if cell[1]=="v":return cell[2]==u
            if cell[1]=="s":return cell[2]==u
            if cell[1]=="T":return cell[2]==u
            return False
        if any(all(in_triangle(c,u) for c in flag) for u in range(4)):out.add(root)
    return out

def component_data(groups,root_of,bnd):
    vertices=sorted(r for r in bnd if len(groups[r][0])==1)
    edges=sorted(r for r in bnd if len(groups[r][0])==2)
    faces=sorted(r for r in bnd if len(groups[r][0])==3)
    dsu=DSU(vertices);ends={}
    for e in edges:
        flag=groups[e][0]
        v0=root_of[flag[:1]][0] if False else root_of[flag[:1]]
        v1=root_of[flag[1:]]
        ends[e]=(v0,v1);dsu.union(v0,v1)
    comps=defaultdict(set)
    for v in vertices:comps[dsu.find(v)].add(v)
    ordered=sorted(comps.values(),key=lambda s:min(s))
    assert len(ordered)==3
    vcomp={v:i for i,c in enumerate(ordered) for v in c}
    ecomp={}
    for e,(a,b) in ends.items():
        assert vcomp[a]==vcomp[b]
        ecomp[e]=vcomp[a]
    fcomp={}
    for f in faces:
        flag=groups[f][0]
        es=[root_of[flag[:i]+flag[i+1:]] for i in range(3)]
        labels={ecomp[e] for e in es};assert len(labels)==1
        fcomp[f]=next(iter(labels))
    result=[]
    for cid,vs in enumerate(ordered):
        es=[e for e in edges if ecomp[e]==cid]
        fs=[f for f in faces if fcomp[f]==cid]
        result.append({"id":cid+1,"vertices":sorted(vs),"edges":es,"faces":fs,"edge_ends":{e:ends[e] for e in es}})
    return result

def graph_cycles(vertices,edges,edge_ends):
    """Return chord IDs and fundamental cycles as integer edge chains."""
    vertices=sorted(vertices);edges=sorted(edges)
    dsu=DSU(vertices);tree=[]
    for e in edges:
        a,b=edge_ends[e]
        if dsu.find(a)!=dsu.find(b):
            dsu.union(a,b);tree.append(e)
    assert len(tree)==len(vertices)-1,(len(vertices),len(tree))
    tree_adj=defaultdict(list)
    for e in tree:
        a,b=edge_ends[e]
        tree_adj[a].append((b,e,1));tree_adj[b].append((a,e,-1))
    chords=[e for e in edges if e not in set(tree)]
    cycles={}
    for chord in chords:
        a,b=edge_ends[chord]
        parent={b:None};q=[b]
        for x in q:
            if x==a:break
            for y,e,sgn in tree_adj[x]:
                if y not in parent:
                    parent[y]=(x,e,sgn);q.append(y)
        assert a in parent
        chain={chord:1};x=a
        # Parent path runs from b toward a. Need chain path b->a.
        while x!=b:
            prev,e,sgn=parent[x]
            # Stored adjacency sign is traversal prev -> x, so this path step is prev->x.
            chain[e]=chain.get(e,0)+sgn
            x=prev
        cycles[chord]=chain
    return chords,cycles,tree

def face_relation_columns(faces,groups,root_of,chord_index):
    columns=[]
    for f in faces:
        flag=groups[f][0];col=defaultdict(int)
        for i in range(3):
            e=root_of[flag[:i]+flag[i+1:]]
            if e in chord_index:col[chord_index[e]]+=(-1)**i
        columns.append({k:v for k,v in col.items() if v})
    return columns

def mod_chain(chain,p):
    return {k:v%p for k,v in chain.items() if v%p}

def main():
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,bounds=core.boundary_matrices(groups,root_of)
    bnd=boundary_roots(groups)
    comps=component_data(groups,root_of,bnd)
    all_vertices=sorted(simplices[0]);all_edges=sorted(simplices[1]);all_faces=sorted(simplices[2])
    global_ends={}
    for e in all_edges:
        flag=groups[e][0]
        global_ends[e]=(root_of[flag[:1]],root_of[flag[1:]])
    gchords,gcycles,gtree=graph_cycles(all_vertices,all_edges,global_ends)
    gchord_index={e:i for i,e in enumerate(gchords)}
    global_rel=face_relation_columns(all_faces,groups,root_of,gchord_index)
    expected_global_cycle_rank=len(all_edges)-len(all_vertices)+1
    assert len(gchords)==expected_global_cycle_rank==673
    output={}
    for p in PRIMES:
        gquot=Quotient(len(gchords),[mod_chain(c,p) for c in global_rel],p)
        assert gquot.image_rank==670 and gquot.quotient_dim==3,(p,gquot.image_rank,gquot.quotient_dim)
        comp_results=[]
        for comp in comps:
            chords,cycles,tree=graph_cycles(comp["vertices"],comp["edges"],comp["edge_ends"])
            cindex={e:i for i,e in enumerate(chords)}
            rel=face_relation_columns(comp["faces"],groups,root_of,cindex)
            cquot=Quotient(len(chords),[mod_chain(c,p) for c in rel],p)
            assert cquot.image_rank==len(chords)-2 and cquot.quotient_dim==2,(p,comp["id"],len(chords),cquot.image_rank,cquot.quotient_dim)
            # Each complement vector is a cycle expressed in the component's
            # fundamental-cycle basis. Push its edge chain into the core basis.
            matrix=[]
            for j in range(2):
                local_coords=cquot.vectors[cquot.image_rank+j]
                edge_chain=defaultdict(int)
                for k,coef in local_coords.items():
                    for e,value in cycles[chords[k]].items():
                        edge_chain[e]+=coef*value
                global_coords={gchord_index[e]:value for e,value in edge_chain.items() if e in gchord_index}
                image=gquot.coordinates(mod_chain(global_coords,p))
                matrix.append(image)
            # matrix is column-oriented, each column is in global H1 basis.
            assert len(matrix)==2 and all(len(col)==3 for col in matrix)
            comp_results.append({"boundary_component":comp["id"],"cells":{"vertices":len(comp["vertices"]),"edges":len(comp["edges"]),"faces":len(comp["faces"])},"boundary_cycle_rank":len(chords),"boundary_relation_rank":cquot.image_rank,"boundary_H1_dimension":2,"inclusion_matrix_columns":matrix})
        output[str(p)]={"compact_core":{"V":len(all_vertices),"E":len(all_edges),"F":len(all_faces),"graph_cycle_rank":len(gchords),"face_relation_rank":gquot.image_rank,"H1_dimension":gquot.quotient_dim},"components":comp_results}
    # Cross-field comparison is meaningful only relative to the deterministic
    # chord/complement choices; the actual bases are computed independently.
    payload={"stage":428,"status":"induced_H1_maps_computed_over_three_finite_fields","method":"Deterministic spanning-tree fundamental-cycle coordinates; quotient by 2-simplex boundary relations using exact modular column reduction; represent each component's two H1 generators by complement cycles and include them into the global graph-cycle coordinates.","fields":output,"limitations":["These are maps over finite fields, not an integral homomorphism H1(T_i;Z)->H1(M;Z).","The bases are algorithmic complements, not geometrically marked meridian-longitude bases; matrix entries depend on those choices.","No Smith normal form over Z is computed.","No matching of the three combinatorial boundary components with the separately reconstructed cusp-link labels is asserted.","No preferred longitude or based peripheral path is identified."],"verifier":"scripts/borromean_stage428_induced_h1_maps_finite_fields.py"}
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for p,data in output.items():
        print("F_"+p,"core H1 dimension",data["compact_core"]["H1_dimension"])
        for c in data["components"]:print(" component",c["boundary_component"],"H1 dim",c["boundary_H1_dimension"],"inclusion columns",c["inclusion_matrix_columns"])
    print("Stage 428: PASS")

if __name__=="__main__":main()
