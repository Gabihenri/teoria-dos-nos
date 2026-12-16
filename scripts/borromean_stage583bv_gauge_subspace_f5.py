#!/usr/bin/env python3
"""Stage 583-BV: basis-independent liftable subspaces for frozen target splitting."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt
P=5; OUT=ROOT/'certificados/borromean_stage583bv_gauge_subspace_f5.json'
def in_span(basis,vector):
    v={k:x%P for k,x in vector.items() if x%P}
    while v:
        p=min(v)
        if p not in basis: return False
        bt.add_scaled(v,basis[p],-v[p])
    return True
def obstruction(xcoords,ycoords,forbidden_x,forbidden_y,n):
    out={r:xcoords.get(r,0) for r in forbidden_x if xcoords.get(r,0)%P}
    out.update({n+r:ycoords.get(r,0) for r in forbidden_y if ycoords.get(r,0)%P})
    return out
def main():
    identity=(bk.IDENTITY,bk.IDENTITY); rels=[]
    for word in bk.RELATORS:
        blocks,end=bk.fox_blocks(word); assert end==identity; bk.check_fundamental_identity(word,blocks,end); rels.append(blocks)
    low,high,_=bk.build_bases(rels,bn.adjacent_generators()); assert len(low)==len(high)==296
    pivots=sorted(low); free=[i for i in range(bk.D) if i not in set(pivots)]; n=len(free); assert n==1579
    fi={a:i for i,a in enumerate(free)}; cyc=(1,2,3,4,0)
    acts=[bn.quotient_action((cyc,bk.IDENTITY),free,fi,low,pivots),bn.quotient_action((bk.IDENTITY,cyc),free,fi,low,pivots)]
    xcols,ycols=(bn.difference_columns(a) for a in acts)
    F={}; dims={}
    for i in range(6):
      for j in range(6):
        cols=[]
        for q in range(n):
          v=bs.apply_power(xcols,{q:1},i); v=bs.apply_power(ycols,v,j); cols.append(v)
        F[i,j]=cols; dims[i,j]=bt.rank(cols)
    global_echelon={}; blocks=[]
    for i in range(5):
      for j in range(5):
        den_basis={}; den_vectors=[]
        for c in F[i+1,j]+F[i,j+1]:
          if bt.insert_basis(den_basis,c): den_vectors.append(c)
        den_rank=len(den_basis)
        selected=[]
        for c in F[i,j]:
          if bt.insert_basis(den_basis,c): selected.append(c)
        assert len(selected)==dims[i,j]-den_rank
        blocks.append({'cell':(i,j),'den':den_vectors,'selected':selected})
    vectors=[]; bycell={}
    for block in blocks:
      cell=block['cell']; bycell[cell]=[]
      for v in block['selected']: bycell[cell].append(len(vectors)); vectors.append(v)
    assert len(vectors)==n
    for k,v in enumerate(vectors): assert bt.insert_with_coordinates(global_echelon,v,k)
    assert len(global_echelon)==n
    xcoord=[bt.coordinates(global_echelon,bs.apply_power(xcols,v,1)) for v in vectors]
    ycoord=[bt.coordinates(global_echelon,bs.apply_power(ycols,v,1)) for v in vectors]
    results=[]
    for block in blocks:
      i,j=block['cell']; target_x=(i+1,j); target_y=(i,j+1)
      allowed_x=set(bycell.get(target_x,[])); allowed_y=set(bycell.get(target_y,[]))
      forbidden_x=[r for r in range(n) if r not in allowed_x]
      forbidden_y=[r for r in range(n) if r not in allowed_y]
      image_basis={}
      for w in block['den']:
        xc=bt.coordinates(global_echelon,bs.apply_power(xcols,w,1))
        yc=bt.coordinates(global_echelon,bs.apply_power(ycols,w,1))
        obs=obstruction(xc,yc,forbidden_x,forbidden_y,n)
        bt.insert_basis(image_basis,obs)
      combined_basis={p:{k:v for k,v in vec.items()} for p,vec in image_basis.items()}
      for colidx in bycell[(i,j)]:
        obs=obstruction(xcoord[colidx],ycoord[colidx],forbidden_x,forbidden_y,n)
        bt.insert_basis(combined_basis,obs)
      obstruction_rank=len(combined_basis)-len(image_basis)
      dimension=len(bycell[(i,j)])
      results.append({'cell':[i,j],'complement_dimension':dimension,'denominator_dimension':len(block['den']),'correction_image_rank':len(image_basis),'basis_independent_obstruction_rank':obstruction_rank,'maximal_liftable_source_subspace_dimension':dimension-obstruction_rank})
    total=sum(r['complement_dimension'] for r in results)
    liftable=sum(r['maximal_liftable_source_subspace_dimension'] for r in results)
    result={'stage':'583-BV','field':'F5','basis_dimension':n,'total_source_dimension':total,'maximal_liftable_subspace_dimension_sum':liftable,'criterion':'For each cell, form the paired forbidden-coordinate obstruction map B:C_ij -> W and correction map L:D_ij -> W induced by (x,y), with target complements frozen. The liftable source subspace is ker(C_ij -> W/im(L)); its dimension is dim(C_ij)-rank([L B])+rank(L). This is invariant under a change of basis in C_ij, but still depends on the chosen source and target complements. It does not solve the coupled global gauge problem.','cells':results,'input_sha256':hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()}
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n'); print(json.dumps(result,sort_keys=True))
if __name__=='__main__': main()
