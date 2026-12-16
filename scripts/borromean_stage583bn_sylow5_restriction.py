#!/usr/bin/env python3
"""Stage 583-BN: restriction of the F5 Fox quotient to a Sylow 5-subgroup."""
import hashlib
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import borromean_stage583bk_f5_fox_module as bk

P=5
D=bk.D
OUT=ROOT/"certificados/borromean_stage583bn_sylow5_restriction.json"

def adjacent_generators():
    ident=bk.IDENTITY
    out=[]
    for factor in range(2):
        for i in range(4):
            p=list(ident); p[i],p[i+1]=p[i+1],p[i]
            out.append((tuple(p),ident) if factor==0 else (ident,tuple(p)))
    return out

def reduce_mod_submodule(vector,basis,pivots):
    v={k:x%P for k,x in vector.items() if x%P}
    for p in pivots:
        q=v.get(p,0)
        if q:
            for k,x in basis[p].items():
                y=(v.get(k,0)-q*x)%P
                if y: v[k]=y
                else: v.pop(k,None)
    return v

def apply_matrix(columns,vector):
    out={}
    for j,c in vector.items():
        if c:
            for i,x in columns[j].items():
                y=(out.get(i,0)+c*x)%P
                if y: out[i]=y
                else: out.pop(i,None)
    return out

def rank_columns(columns):
    basis={}
    for col in columns:
        bk.sparse_insert(basis,col)
    return len(basis)

def difference_columns(action):
    out=[]
    for j,col in enumerate(action):
        v=dict(col)
        v[j]=(v.get(j,0)-1)%P
        out.append({k:x for k,x in v.items() if x})
    return out

def quotient_action(g,free,free_index,low,pivots):
    perm=bk.point_permutation(g)
    columns=[]
    for ambient in free:
        image=bk.translate_flat_vector({ambient:1},perm)
        normal=reduce_mod_submodule(image,low,pivots)
        assert all(k in free_index for k in normal)
        columns.append({free_index[k]:v for k,v in normal.items() if v})
    return columns

def main():
    ident=(bk.IDENTITY,bk.IDENTITY)
    relator_blocks=[]
    for word in bk.RELATORS:
        blocks,end=bk.fox_blocks(word)
        assert end==ident
        bk.check_fundamental_identity(word,blocks,end)
        relator_blocks.append(blocks)

    low,high,closure_rows=bk.build_bases(relator_blocks,adjacent_generators())
    assert len(low)==len(high)==296
    pivots=sorted(low)
    pivot_set=set(pivots)
    free=[i for i in range(D) if i not in pivot_set]
    n=len(free)
    assert n==1579
    free_index={ambient:i for i,ambient in enumerate(free)}

    cycle=(1,2,3,4,0)
    cyc_a=(cycle,bk.IDENTITY)
    cyc_b=(bk.IDENTITY,cycle)
    for g in (cyc_a,cyc_b):
        power=ident
        for _ in range(5):
            power=bk.pair_comp(power,g)
        assert power==ident

    actions=[
      quotient_action(cyc_a,free,free_index,low,pivots),
      quotient_action(cyc_b,free,free_index,low,pivots)
    ]
    diffs=[difference_columns(a) for a in actions]
    ranks=[rank_columns(x) for x in diffs]

    # Check the induced C5 x C5 action on every quotient basis vector.
    order_checks=0
    commutation_checks=0
    for j in range(n):
        e={j:1}
        for action in actions:
            value=e
            for _ in range(5):
                value=apply_matrix(action,value)
            assert value==e
            order_checks+=1
        lhs=apply_matrix(actions[0],apply_matrix(actions[1],e))
        rhs=apply_matrix(actions[1],apply_matrix(actions[0],e))
        assert lhs==rhs
        commutation_checks+=1

    # P-coinvariants: quotient by the sum of the two augmentation images.
    coinvariant_span={}
    for family in diffs:
        for col in family:
            bk.sparse_insert(coinvariant_span,col)
    coinvariant_dim=n-len(coinvariant_span)

    # P-invariants: kernel of v |-> ((a-1)v,(b-1)v).
    stacked_columns=[]
    for j in range(n):
        stacked={}
        for factor,family in enumerate(diffs):
            for row,value in family[j].items():
                stacked[factor*n+row]=value
        stacked_columns.append(stacked)
    stacked_rank=rank_columns(stacked_columns)
    invariant_dim=n-stacked_rank

    # Restriction to a nontrivial p-group is not semisimple: every simple
    # F5[P]-module is trivial, while either nonzero augmentation operator
    # witnesses a nontrivial action.
    assert ranks[0]>0 and ranks[1]>0
    assert invariant_dim<n

    result={
      "stage":"583-BN","field":"F5","ambient_group":"S5 x S5",
      "sylow_5_subgroup":"C5 x C5","sylow_order":25,
      "ambient_fox_dimension":D,"fox_submodule_dimension":len(low),
      "quotient_dimension":n,
      "augmentation_operator_ranks":[ranks[0],ranks[1]],
      "sylow5_invariant_dimension":invariant_dim,
      "sylow5_coinvariant_dimension":coinvariant_dim,
      "fixed_space_codimension":n-invariant_dim,
      "order_five_basis_checks":order_checks,
      "cross_factor_commutation_basis_checks":commutation_checks,
      "induced_action_verified":True,
      "restricted_module_nonsemisimple":True,
      "input_sha256":hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),
      "interpretation":"The restriction of Q to a Sylow 5-subgroup C5 x C5 is non-semisimple because the only simple module for a finite 5-group over F5 is the trivial module, while both chosen order-five generators act nontrivially. These calculations concern the finite representation only and do not decide normal-closure membership."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":
    main()
