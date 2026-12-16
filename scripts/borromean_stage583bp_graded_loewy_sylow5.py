#!/usr/bin/env python3
"""Stage 583-BP: monomial images and induced operators on the Loewy graded module."""
import hashlib
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn

P=5
D=bk.D
OUT=ROOT/"certificados/borromean_stage583bp_graded_loewy_sylow5.json"

def reduce_vector(basis, vector):
    v={k:x%P for k,x in vector.items() if x%P}
    for pivot in sorted(basis):
        q=v.get(pivot,0)
        if q:
            for key,value in basis[pivot].items():
                z=(v.get(key,0)-q*value)%P
                if z: v[key]=z
                else: v.pop(key,None)
    return v

def compose_on_basis(xcols,ycols,n,i,j):
    cols=[]
    for q in range(n):
        v={q:1}
        for _ in range(i):
            v=bn.apply_matrix(xcols,v)
        for _ in range(j):
            v=bn.apply_matrix(ycols,v)
        cols.append(v)
    return cols

def extend_quotient_basis(lower_basis, upper_basis):
    combined={p:dict(v) for p,v in lower_basis.items()}
    reps=[]
    for v in upper_basis.values():
        rem=reduce_vector(combined,v)
        if rem:
            before=len(combined)
            bk.sparse_insert(combined,rem)
            if len(combined)>before:
                reps.append(rem)
    return reps

def induced_rank(operator, representatives, target_lower):
    basis={}
    images=[]
    for v in representatives:
        image=bn.apply_matrix(operator,v)
        rem=reduce_vector(target_lower,image)
        images.append(rem)
        bk.sparse_insert(basis,rem)
    return len(basis)

def main():
    identity=(bk.IDENTITY,bk.IDENTITY)
    relator_blocks=[]
    for word in bk.RELATORS:
        blocks,end=bk.fox_blocks(word)
        assert end==identity
        bk.check_fundamental_identity(word,blocks,end)
        relator_blocks.append(blocks)

    low,high,_=bk.build_bases(relator_blocks,bn.adjacent_generators())
    assert len(low)==len(high)==296
    pivots=sorted(low)
    free=[i for i in range(D) if i not in set(pivots)]
    n=len(free)
    assert n==1579
    free_index={ambient:i for i,ambient in enumerate(free)}
    cycle=(1,2,3,4,0)
    actions=[
      bn.quotient_action((cycle,bk.IDENTITY),free,free_index,low,pivots),
      bn.quotient_action((bk.IDENTITY,cycle),free,free_index,low,pivots)
    ]
    xcols=bn.difference_columns(actions[0])
    ycols=bn.difference_columns(actions[1])

    # Reconstruct the radical filtration J^k Q for J=(x,y).
    current={i:{i:1} for i in range(n)}
    radical=[current]
    dims=[n]
    for _ in range(9):
        nxt={}
        for v in current.values():
            bk.sparse_insert(nxt,bn.apply_matrix(xcols,v))
            bk.sparse_insert(nxt,bn.apply_matrix(ycols,v))
        current=nxt
        radical.append(current)
        dims.append(len(current))
        if not current:
            break
    assert dims==[1579,1504,1360,1158,898,580,348,174,58,0]
    layer_dims=[dims[k]-dims[k+1] for k in range(len(dims)-1)]

    # Compute all monomial image dimensions x^i y^j Q, 0<=i,j<5.
    monomial={}
    for i in range(5):
        for j in range(5):
            cols=compose_on_basis(xcols,ycols,n,i,j)
            monomial[f"{i},{j}"]=bn.rank_columns(cols)
    assert monomial["0,0"]==n
    assert monomial["1,0"]==1220 and monomial["0,1"]==1212
    assert monomial["5,0"]==0 and monomial["0,5"]==0

    # On each Loewy layer L_k=J^kQ/J^(k+1)Q, compute ranks of
    # induced degree-one maps x,y into L_(k+1), modulo J^(k+2).
    induced=[]
    for k in range(len(layer_dims)):
        reps=extend_quotient_basis(radical[k+1],radical[k])
        assert len(reps)==layer_dims[k]
        target=radical[k+2] if k+2<len(radical) else {}
        rx=induced_rank(xcols,reps,target)
        ry=induced_rank(ycols,reps,target)
        induced.append({"layer":k,"dimension":layer_dims[k],
                        "x_map_rank":rx,"y_map_rank":ry})
    assert len(induced)==9

    # Verify commutation and fifth-power relations on every quotient basis vector.
    commutation=0
    nilpotence=0
    for q in range(n):
        e={q:1}
        for cols in (xcols,ycols):
            v=e
            for _ in range(5):
                v=bn.apply_matrix(cols,v)
            assert not v
            nilpotence+=1
        assert bn.apply_matrix(xcols,bn.apply_matrix(ycols,e))==bn.apply_matrix(ycols,bn.apply_matrix(xcols,e))
        commutation+=1

    result={
      "stage":"583-BP","field":"F5","group":"C5 x C5",
      "quotient_dimension":n,
      "radical_dimensions_JkQ":dims,
      "loewy_layer_dimensions":layer_dims,
      "monomial_image_dimensions_xi_yj_Q":monomial,
      "induced_degree_one_maps_on_associated_graded":induced,
      "order_five_nilpotence_checks":nilpotence,
      "commutation_checks":commutation,
      "associated_graded_action_verified":True,
      "input_sha256":hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),
      "interpretation":"The monomial ranks describe images x^i y^j Q in the original module. The induced maps are the degree-one maps between Loewy layers J^kQ/J^(k+1)Q, computed modulo J^(k+2)Q. These data describe the associated graded module for the total-degree Loewy filtration; they do not assert a direct-sum bigrading or determine the radical for the full S5 x S5 algebra."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":
    main()
