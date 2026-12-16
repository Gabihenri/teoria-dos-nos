#!/usr/bin/env python3
"""Stage 583-BR: associated bigraded quotients of the monomial bifiltration."""
import hashlib, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn

OUT=ROOT/"certificados/borromean_stage583br_bifiltered_graded_quotients_f5.json"

def apply_power(columns, vector, exponent):
    value=vector
    for _ in range(exponent):
        value=bn.apply_matrix(columns,value)
    return value

def rank(columns):
    return bn.rank_columns(columns)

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
    free=[i for i in range(bk.D) if i not in set(pivots)]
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
            dims[i,j]=rank(cols)

    # For each cell, compute the denominator inside F_ij exactly.
    quotient_dims=[]
    denominator_dims=[]
    intersection_dims=[]
    product_intersection_equal=[]
    containment_checks=0
    for i in range(5):
        qrow=[]; drow=[]; irow=[]; erow=[]
        for j in range(5):
            A=F[i+1,j]
            B=F[i,j+1]
            C=F[i,j]
            AB=rank(A+B)
            # Both successor images must lie in F_ij.
            assert rank(C+A)==dims[i,j]
            assert rank(C+B)==dims[i,j]
            containment_checks+=2
            qdim=dims[i,j]-AB
            assert qdim>=0
            inter=dims[i+1,j]+dims[i,j+1]-AB
            # Test the stronger identity F_(i+1,j) cap F_(i,j+1)=F_(i+1,j+1).
            product=F[i+1,j+1]
            product_dim=dims[i+1,j+1]
            combined_inter_test=A+B+product
            assert rank(combined_inter_test)==AB
            equal=(inter==product_dim)
            # Inclusion of product in both factors is checked by rank stability.
            assert rank(A+product)==dims[i+1,j]
            assert rank(B+product)==dims[i,j+1]
            qrow.append(qdim); drow.append(AB); irow.append(inter); erow.append(equal)
        quotient_dims.append(qrow)
        denominator_dims.append(drow)
        intersection_dims.append(irow)
        product_intersection_equal.append(erow)

    # Dimensions along rows/columns are monotone; all cells satisfy filtration inclusions.
    for i in range(5):
        for j in range(5):
            assert dims[i+1,j]<=dims[i,j]
            assert dims[i,j+1]<=dims[i,j]
    # The bifiltered quotient dimensions must be nonnegative and bounded by F_ij.
    assert all(0<=v<=dims[i,j] for i,row in enumerate(quotient_dims) for j,v in enumerate(row))

    result={
      "stage":"583-BR","field":"F5","group":"C5 x C5",
      "quotient_dimension":n,
      "monomial_image_dimensions_6x6":[[dims[i,j] for j in range(6)] for i in range(6)],
      "associated_bigraded_quotient_dimensions_5x5":quotient_dims,
      "denominator_sum_dimensions_5x5":denominator_dims,
      "successor_intersection_dimensions_5x5":intersection_dims,
      "successor_intersection_equals_product_image_5x5":product_intersection_equal,
      "all_successor_intersections_equal_products":all(all(row) for row in product_intersection_equal),
      "filtration_containment_checks":containment_checks,
      "input_sha256":hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),
      "interpretation":"G_ij=F_ij/(F_(i+1,j)+F_(i,j+1)); its dimension is dim(F_ij)-dim(denominator). The intersection of the two successor subspaces is tested independently against F_(i+1,j+1) by exact ranks. These are associated bifiltered quotients, not a direct-sum decomposition of Q."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":
    main()
