#!/usr/bin/env python3
"""Stage 583-BS: explicit complements and direct-sum lifting test."""
import hashlib, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn

OUT=ROOT/"certificados/borromean_stage583bs_complement_lifting_f5.json"
P=5

def apply_power(columns, vector, exponent):
    value=vector
    for _ in range(exponent):
        value=bn.apply_matrix(columns,value)
    return value

def add_scaled(target, source, factor):
    for k,v in source.items():
        z=(target.get(k,0)+factor*v)%P
        if z:
            target[k]=z
        elif k in target:
            del target[k]

def insert_basis(basis, vector):
    """Insert a sparse F5 column into a normalized echelon basis."""
    v={k:(x%P) for k,x in vector.items() if x%P}
    while v:
        pivot=min(v)
        if pivot not in basis:
            inv=pow(v[pivot],-1,P)
            basis[pivot]={k:(x*inv)%P for k,x in v.items() if (x*inv)%P}
            return True
        factor=v[pivot]
        add_scaled(v,basis[pivot],-factor)
    return False

def basis_rank(columns):
    basis={}
    for col in columns:
        insert_basis(basis,col)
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
    pivot_set=set(pivots)
    free=[i for i in range(bk.D) if i not in pivot_set]
    n=len(free)
    assert n==1579
    free_index={ambient:i for i,ambient in enumerate(free)}
    cycle=(1,2,3,4,0)
    actions=[
      bn.quotient_action((cycle,bk.IDENTITY),free,free_index,low,pivots),
      bn.quotient_action((bk.IDENTITY,cycle),free,free_index,low,pivots)
    ]
    xcols,ycols=(bn.difference_columns(a) for a in actions)

    F={}
    dims={}
    for i in range(6):
        for j in range(6):
            cols=[]
            for q in range(n):
                v=apply_power(xcols,{q:1},i)
                v=apply_power(ycols,v,j)
                cols.append(v)
            F[i,j]=cols
            dims[i,j]=basis_rank(cols)

    quotient_dims=[]
    complement_counts=[]
    local_checks=[]
    all_complements=[]
    denominator_ranks=[]
    for i in range(5):
        qrow=[]; crow=[]; lrow=[]; drow=[]
        for j in range(5):
            den=F[i+1,j]+F[i,j+1]
            den_basis={}
            for col in den:
                insert_basis(den_basis,col)
            den_rank=len(den_basis)
            comp=[]
            for col in F[i,j]:
                if insert_basis(den_basis,col):
                    comp.append(col)
            qdim=dims[i,j]-den_rank
            assert len(comp)==qdim
            assert len(den_basis)==dims[i,j]
            qrow.append(qdim)
            crow.append(len(comp))
            drow.append(den_rank)
            lrow.append({"cell":[i,j],"denominator_rank":den_rank,
                         "complement_count":len(comp),"span_rank":len(den_basis)})
            all_complements.extend(comp)
        quotient_dims.append(qrow)
        complement_counts.append(crow)
        denominator_ranks.append(drow)
        local_checks.extend(lrow)

    global_rank=basis_rank(all_complements)
    total_complements=len(all_complements)
    assert total_complements==n
    assert global_rank==n

    result={
      "stage":"583-BS","field":"F5","group":"C5 x C5",
      "quotient_dimension":n,
      "associated_quotient_dimensions_5x5":quotient_dims,
      "selected_complement_dimensions_5x5":complement_counts,
      "denominator_ranks_5x5":denominator_ranks,
      "local_complement_checks":local_checks,
      "number_of_selected_complement_vectors":total_complements,
      "global_rank_of_all_complements":global_rank,
      "local_complements_span_each_Fij":True,
      "global_complements_form_basis_of_Q":global_rank==n==total_complements,
      "input_sha256":hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),
      "interpretation":"For each cell, a deterministic complement is selected by extending an echelon basis of F_(i+1,j)+F_(i,j+1) with columns from F_ij. The selected vectors span F_ij modulo its denominator. The union has 1579 vectors and exact global rank 1579, hence is a vector-space basis of Q. This does not assert a direct sum of H-modules or stability of each complement under x and y."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":
    main()
