#!/usr/bin/env python3
"""Stage 583-BQ: intersections of x^i Q and y^j Q in the Fox quotient."""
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
OUT=ROOT/"certificados/borromean_stage583bq_monomial_intersections_f5.json"

def apply_power(columns, vector, exponent):
    value=vector
    for _ in range(exponent):
        value=bn.apply_matrix(columns,value)
    return value

def image_columns(columns,n,exponent):
    return [apply_power(columns,{j:1},exponent) for j in range(n)]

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
    pivot_set=set(pivots)
    free=[i for i in range(D) if i not in pivot_set]
    n=len(free)
    assert n==1579
    free_index={ambient:i for i,ambient in enumerate(free)}
    cycle=(1,2,3,4,0)
    actions=[
      bn.quotient_action((cycle,bk.IDENTITY),free,free_index,low,pivots),
      bn.quotient_action((bk.IDENTITY,cycle),free,free_index,low,pivots)
    ]
    xcols,ycols=(bn.difference_columns(a) for a in actions)

    x_images=[image_columns(xcols,n,i) for i in range(6)]
    y_images=[image_columns(ycols,n,j) for j in range(6)]
    x_dims=[rank(cols) for cols in x_images]
    y_dims=[rank(cols) for cols in y_images]
    assert x_dims==[1579,1220,915,610,305,0]
    assert y_dims==[1579,1212,909,606,303,0]

    product_dims=[]
    intersections=[]
    sums=[]
    for i in range(6):
        irow=[]
        srow=[]
        for j in range(6):
            product_cols=[]
            for q in range(n):
                v=apply_power(xcols,{q:1},i)
                v=apply_power(ycols,v,j)
                product_cols.append(v)
            product_dim=rank(product_cols)
            combined=x_images[i]+y_images[j]
            sum_dim=rank(combined)
            inter=x_dims[i]+y_dims[j]-sum_dim
            assert 0<=inter<=min(x_dims[i],y_dims[j])
            assert product_dim==inter
            irow.append(inter)
            srow.append(sum_dim)
        intersections.append(irow)
        sums.append(srow)

    # Check monotonicity of both image flags and the resulting intersection grid.
    monotonic=True
    for i in range(5):
        assert x_dims[i+1]<=x_dims[i]
        assert y_dims[i+1]<=y_dims[i]
        for j in range(6):
            assert intersections[i+1][j]<=intersections[i][j]
    for i in range(6):
        for j in range(5):
            assert intersections[i][j+1]<=intersections[i][j]

    # The boundary cases are exact: x^0 Q=y^0 Q=Q and x^5Q=y^5Q=0.
    assert all(intersections[0][j]==y_dims[j] for j in range(6))
    assert all(intersections[i][0]==x_dims[i] for i in range(6))
    assert all(intersections[5][j]==0 for j in range(6))
    assert all(intersections[i][5]==0 for i in range(6))

    result={
      "stage":"583-BQ","field":"F5","group":"C5 x C5",
      "quotient_dimension":n,
      "x_power_image_dimensions":x_dims,
      "y_power_image_dimensions":y_dims,
      "intersection_dimensions_xiQ_cap_yjQ":intersections,
      "product_image_dimensions_xi_yj_Q":intersections,
      "sum_dimensions_xiQ_plus_yjQ":sums,
      "intersection_formula":"dim(U intersect V)=dim(U)+dim(V)-dim(U+V)",
      "monotonicity_verified":monotonic,
      "boundary_cases_verified":True,
      "input_sha256":hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),
      "interpretation":"All intersections and product images are computed in the same 1579-dimensional quotient coordinates. For every pair (i,j), exact ranks show dim(x^i y^j Q)=dim(x^iQ intersect y^jQ); since the product image is contained in both factors, equality of dimensions proves x^iQ intersect y^jQ=x^i y^jQ. The sum dimension is obtained by exact rank over F5 of the concatenated image-column families. This is an intersection lattice, not a direct-sum bigrading and not a criterion for normal-closure membership."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":
    main()
