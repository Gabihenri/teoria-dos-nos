#!/usr/bin/env python3
"""Stage 583-BG: blockwise Fox module over F7[S5 x S5]."""
import itertools, json
from collections import deque
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/"stage583bg_inputs.txt"
OUT=ROOT/"certificados/borromean_stage583bg_split_group_algebra_fox.json"
P=7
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
SHAPES=[(5,),(4,1),(3,2),(3,1,1),(2,2,1),(2,1,1,1),(1,1,1,1,1)]
CYCLE_REPS=[
 (0,1,2,3,4),(1,0,2,3,4),(1,0,3,2,4),
 (1,2,0,3,4),(1,2,0,4,3),(1,2,3,0,4),(1,2,3,4,0)
]
ID=(0,1,2,3,4)

def compose(p,q):
    return tuple(p[q[k]] for k in range(5))
def inverse(p):
    out=[0]*5
    for i,v in enumerate(p): out[v]=i
    return tuple(out)
def partitions(n,maximum=None):
    if n==0:return [()]
    if maximum is None:maximum=n
    out=[]
    for k in range(min(n,maximum),0,-1):
        for tail in partitions(n-k,k):out.append((k,)+tail)
    return out
def standard_tableaux(shape):
    cells=[(r,c) for r,length in enumerate(shape) for c in range(length)]
    out=[]
    for values in itertools.permutations(range(1,sum(shape)+1)):
        t=dict(zip(cells,values))
        rows=all(t[(r,c)]<t[(r,c+1)] for r,length in enumerate(shape) for c in range(length-1))
        cols=all(t[(r,c)]<t[(r+1,c)] for r in range(len(shape)-1) for c in range(shape[r+1]))
        if rows and cols:out.append(tuple(values))
    return out
def rank_mod(rows,p):
    if not rows:return 0
    a=[[int(x)%p for x in row] for row in rows]
    m,n=len(a),len(a[0]); r=0
    for c in range(n):
        pivot=next((i for i in range(r,m) if a[i][c]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        scale=pow(a[r][c],-1,p)
        a[r]=[(x*scale)%p for x in a[r]]
        for i in range(r+1,m):
            q=a[i][c]
            if q:a[i]=[(a[i][j]-q*a[r][j])%p for j in range(n)]
        r+=1
        if r==m:break
    return r
def seminormal_representation(shape,p):
    tabs=standard_tableaux(shape); idx={t:i for i,t in enumerate(tabs)}
    d=len(tabs); positions=[]
    for t in tabs:
        pos={}; k=0
        for r,length in enumerate(shape):
            for c in range(length):
                pos[t[k]]=(r,c); k+=1
        positions.append(pos)
    generators=[]
    for i in range(1,5):
        s=np.zeros((d,d),dtype=np.int64)
        for col,t in enumerate(tabs):
            a=positions[col][i]; b=positions[col][i+1]
            content=lambda z:z[1]-z[0]
            r=content(b)-content(a); invr=pow(r%p,-1,p)
            swapped=list(t); ia=swapped.index(i); ib=swapped.index(i+1)
            swapped[ia],swapped[ib]=swapped[ib],swapped[ia]
            swapped=tuple(swapped); s[col,col]=invr
            if swapped in idx:s[idx[swapped],col]=(1+invr)%p
            else:
                assert r in (1,-1),(shape,t,i,r)
                s[col,col]=1 if r==1 else p-1
        generators.append(s)
    eye=np.eye(d,dtype=np.int64)
    for s in generators:assert np.array_equal((s@s)%p,eye)
    for i in range(3):
        left=generators[i]@generators[i+1]@generators[i]
        right=generators[i+1]@generators[i]@generators[i+1]
        assert np.array_equal(left%p,right%p),(shape,i)
    for i in range(4):
        for j in range(4):
            if abs(i-j)>1:
                assert np.array_equal((generators[i]@generators[j])%p,
                                      (generators[j]@generators[i])%p)
    commutant=[]
    for s in generators:
        for i in range(d):
            for j in range(d):
                row=[0]*(d*d)
                for k in range(d):
                    row[i*d+k]=(row[i*d+k]+int(s[k,j]))%p
                    row[k*d+j]=(row[k*d+j]-int(s[i,k]))%p
                commutant.append(row)
    assert d*d-rank_mod(commutant,p)==1,(shape,"commutant is not scalar")
    return tabs,generators
def group_matrices(generators,p):
    d=len(generators[0]); identity=np.eye(d,dtype=np.int64)
    adjacent=[]
    for i in range(4):
        a=list(range(5));a[i],a[i+1]=a[i+1],a[i];adjacent.append(tuple(a))
    mats={ID:identity}; queue=deque([ID])
    while queue:
        current=queue.popleft()
        for i,s in enumerate(adjacent):
            nxt=compose(current,s)
            if nxt not in mats:
                mats[nxt]=(mats[current]@generators[i])%p
                queue.append(nxt)
    assert len(mats)==120
    return mats
def trace_matrix(a):
    return sum(int(a[i,i]) for i in range(a.shape[0]))%P
def read_candidates():
    tokens=iter(INPUT.read_text().split()); n=int(next(tokens)); out={}
    for _ in range(n):
        key=(int(next(tokens)),int(next(tokens))); words=[]
        for _j in range(3):
            length=int(next(tokens));words.append(tuple(int(next(tokens)) for _ in range(length)))
        assert key not in out;out[key]=words
    try:next(tokens);raise AssertionError("trailing candidate data")
    except StopIteration:pass
    assert len(out)==612
    assert sorted(k[0] for k in out)==[0]*204+[1]*204+[2]*204
    return out
def eval_perm_word(word,images):
    value=ID
    for letter in word:
        g=images[abs(letter)-1]
        value=compose(value,g if letter>0 else inverse(g))
    return value
def make_terms(word,reps_a,reps_b,images_a,images_b,p):
    prefix_a=[np.eye(len(x[ID]),dtype=np.int64) for x in reps_a]
    prefix_b=[np.eye(len(x[ID]),dtype=np.int64) for x in reps_b]
    terms=[]
    for letter in word:
        j=abs(letter)-1
        if letter>0:
            pa=[x.copy() for x in prefix_a];pb=[x.copy() for x in prefix_b]
            terms.append((j,1,pa,pb))
            prefix_a=[(prefix_a[k]@reps_a[k][images_a[j]])%p for k in range(7)]
            prefix_b=[(prefix_b[k]@reps_b[k][images_b[j]])%p for k in range(7)]
        else:
            ia=inverse(images_a[j]);ib=inverse(images_b[j])
            prefix_a=[(prefix_a[k]@reps_a[k][ia])%p for k in range(7)]
            prefix_b=[(prefix_b[k]@reps_b[k][ib])%p for k in range(7)]
            terms.append((j,-1,[x.copy() for x in prefix_a],[x.copy() for x in prefix_b]))
    return terms
def derivatives_from_terms(terms,a,b,d,p):
    deriv=[np.zeros((d,d),dtype=np.int64) for _ in range(3)]
    for j,sign,pa,pb in terms:deriv[j]=(deriv[j]+sign*np.kron(pa[a],pb[b]))%p
    return deriv
def build_row_basis(relator_derivatives,p,d):
    width=3*d;rows=[]
    for rel in relator_derivatives:
        for k in range(d):
            v=[]
            for j in range(3):v.extend(int(x)%p for x in rel[j][k,:])
            rows.append(v)
    matrix=np.array(rows,dtype=np.int64)%p
    pivot_cols=[];pivot_row=0
    for col in range(width):
        chosen=next((i for i in range(pivot_row,len(matrix)) if matrix[i,col]),None)
        if chosen is None:continue
        matrix[[pivot_row,chosen]]=matrix[[chosen,pivot_row]]
        scale=pow(int(matrix[pivot_row,col]),-1,p)
        matrix[pivot_row,:]=(matrix[pivot_row,:]*scale)%p
        for i in range(len(matrix)):
            if i==pivot_row:continue
            q=int(matrix[i,col])
            if q:matrix[i,:]=(matrix[i,:]-q*matrix[pivot_row,:])%p
        pivot_cols.append(col);pivot_row+=1
        if pivot_row==len(matrix):break
    return pivot_cols,matrix[:pivot_row,:].copy()
def vector_in_module(deriv,basis,p,d):
    pivot_cols,rows=basis
    vectors=np.concatenate([x.T for x in deriv],axis=0).T
    # vectors now has one row per output coordinate, with the three
    # derivative matrices concatenated horizontally.
    if len(pivot_cols)==3*d:return True,None
    free_cols=[c for c in range(3*d) if c not in set(pivot_cols)]
    residual=(vectors[:,free_cols]-
              (vectors[:,pivot_cols]@rows[:,free_cols]))%p
    bad=np.argwhere(np.any(residual!=0,axis=1))
    return (False,int(bad[0,0])) if len(bad) else (True,None)
def main():
    assert P>5 and 14400%P!=0
    assert partitions(5)==SHAPES
    rep_matrices=[];dims=[];character_rows=[]
    for shape in SHAPES:
        tabs,gens=seminormal_representation(shape,P)
        matrices=group_matrices(gens,P)
        rep_matrices.append(matrices);dims.append(len(tabs))
        character_rows.append([trace_matrix(matrices[x]) for x in CYCLE_REPS])
    assert len(set(tuple(x) for x in character_rows))==7
    assert sum(d*d for d in dims)==120
    for images in (RHO_BD,RHO_BE):
        for rel in RELATORS:assert eval_perm_word(rel,images)==ID
        generated={ID};q=deque([ID])
        while q:
            x=q.popleft()
            for g in images:
                for h in (g,inverse(g)):
                    y=compose(x,h)
                    if y not in generated:generated.add(y);q.append(y)
        assert len(generated)==120
    candidates=read_candidates()
    for words in candidates.values():
        for word in words:
            assert eval_perm_word(word,RHO_BD)==ID
            assert eval_perm_word(word,RHO_BE)==ID
    relator_terms=[make_terms(w,rep_matrices,rep_matrices,RHO_BD,RHO_BE,P) for w in RELATORS]
    blocks=[];block_summary=[]
    for a in range(7):
        for b in range(7):
            d=dims[a]*dims[b]
            rel_derivs=[derivatives_from_terms(t,a,b,d,P) for t in relator_terms]
            basis=build_row_basis(rel_derivs,P,d)
            blocks.append((a,b,d,basis))
            block_summary.append({"partition_pair":[list(SHAPES[a]),list(SHAPES[b])],
                "matrix_size":d,"rowspace_rank":len(basis[0]),"ambient_row_width":3*d,
                "generating_rows":3*d})
    conjugate=(1,)+RELATORS[0]+(-1,)
    controls=[("R1",RELATORS[0]),("R2",RELATORS[1]),("R3",RELATORS[2]),("m1_R1_m1^-1",conjugate)]
    for a,b,d,basis in blocks:
        for name,word in controls:
            deriv=derivatives_from_terms(make_terms(word,rep_matrices,rep_matrices,RHO_BD,RHO_BE,P),a,b,d,P)
            ok,_=vector_in_module(deriv,basis,P,d);assert ok,(name,a,b)
    neg_terms=make_terms((1,),rep_matrices,rep_matrices,RHO_BD,RHO_BE,P)
    negative_control_rejected=False
    for a,b,d,basis in blocks:
        deriv=derivatives_from_terms(neg_terms,a,b,d,P)
        ok,_=vector_in_module(deriv,basis,P,d)
        if not ok:negative_control_rejected=True
    assert negative_control_rejected
    excluded={}
    for key,words in sorted(candidates.items()):
        witness=None
        # Build each candidate's three Fox derivative term streams once,
        # then reuse them in all 49 simple blocks.
        candidate_terms=[make_terms(word,rep_matrices,rep_matrices,RHO_BD,RHO_BE,P)
                         for word in words]
        for a,b,d,basis in blocks:
            for wi,terms in enumerate(candidate_terms,1):
                deriv=derivatives_from_terms(terms,a,b,d,P)
                ok,row=vector_in_module(deriv,basis,P,d)
                if not ok:
                    witness={"pattern_index":key[0],"candidate_index_in_stage582":key[1],
                        "target_relator":f"R{wi}","partition_pair":[list(SHAPES[a]),list(SHAPES[b])],
                        "matrix_size":d,"failed_output_row":row,"block_rowspace_rank":len(basis[0])}
                    break
            if witness:break
        if witness:excluded[f"{key[0]}:{key[1]}"]=witness
    summary={"candidate_maps":len(candidates),"separated":len(excluded),
             "not_separated":len(candidates)-len(excluded)}
    cert={"stage":"583-BG","status":"complete_split_semisimple_blockwise_fox_test",
      "quotient":"S5 x S5","quotient_order":14400,"coefficient_field":"F7",
      "field_characteristic_does_not_divide_group_order":True,
      "irreducible_s5_shapes":[list(x) for x in SHAPES],"irreducible_dimensions":dims,
      "sum_of_squares_s5":sum(d*d for d in dims),
      "s5_commutant_dimension_one_for_each_irrep":True,
      "s5_character_rows_on_seven_cycle_types":character_rows,
      "s5_irreps_pairwise_inequivalent":True,
      "product_irreducible_blocks":len(blocks),
      "sum_of_squares_product_blocks":sum(x["matrix_size"]**2 for x in block_summary),
      "largest_product_matrix_block":max(dims)**2,"blockwise_ranks":block_summary,
      "fox_convention":"Left Fox derivatives: d(uv)=d(u)+rho(u)d(v).",
      "module_reduction":"For each split matrix block M_d(F7), the left module generated by three relator derivative tuples is tested via the row space of the 3d x 3d matrix formed by concatenating their d rows. Membership is checked for every output row of each candidate derivative tuple.",
      "controls":{"three_defining_relators_pass_all_blocks":True,
        "conjugate_m1_R1_m1_inverse_passes_all_blocks":True,"negative_control_m1_rejected":negative_control_rejected},
      "candidate_summary":summary,"separation_witnesses":list(excluded.values()),
      "all_612_candidates_map_to_identity_in_both_S5_quotients":True,
      "limitations":["The calculation is over F7 and the explicit quotient S5 x S5 only.",
        "A candidate failing in any simple block is excluded from the full normal closure.",
        "Passing all blocks is only absence of this Fox-module obstruction, not proof of normal-closure membership.",
        "No peripheral or geometric realization is established."]}
    OUT.parent.mkdir(parents=True,exist_ok=True);OUT.write_text(json.dumps(cert,indent=2)+"\n")
    print(json.dumps({"summary":summary,"blocks":len(blocks),"max_block":max(dims)**2,
      "block_ranks":[x["rowspace_rank"] for x in block_summary]},indent=2))
if __name__=="__main__":main()
