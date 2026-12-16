#!/usr/bin/env python3
"""Stage 583-BW: compatibility of locally liftable subspaces under x and y."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt
P=5; OUT=ROOT/'certificados/borromean_stage583bw_compatibility_f5.json'

def reduce_mod(basis,vector):
    # Eliminate every pivot of the correction image, even when a
    # non-pivot coordinate with a smaller index remains in the vector.
    v={k:x%P for k,x in vector.items() if x%P}
    for p in sorted(basis):
        if p in v:
            bt.add_scaled(v,basis[p],-v[p])
    return v

def kernel_from_columns(columns):
    """Return independent relations among columns, using sparse F5 elimination."""
    pivots={}; kernel=[]
    for col_index,col in enumerate(columns):
        v={k:x%P for k,x in col.items() if x%P}
        coeff={col_index:1}
        while v:
            p=min(v)
            if p not in pivots:
                inv=pow(v[p],-1,P)
                pivots[p]=(
                    {k:(x*inv)%P for k,x in v.items() if (x*inv)%P},
                    {k:(x*inv)%P for k,x in coeff.items() if (x*inv)%P}
                )
                break
            pv,pc=pivots[p]; factor=v[p]
            bt.add_scaled(v,pv,-factor); bt.add_scaled(coeff,pc,-factor)
        if not v:
            kernel.append(coeff)
    return kernel,len(pivots)

def obstruction(xcoords,ycoords,forbidden_x,forbidden_y,n):
    out={r:xcoords.get(r,0)%P for r in forbidden_x if xcoords.get(r,0)%P}
    out.update({n+r:ycoords.get(r,0)%P for r in forbidden_y if ycoords.get(r,0)%P})
    return out

def main():
    identity=(bk.IDENTITY,bk.IDENTITY); rels=[]
    for word in bk.RELATORS:
        blocks,end=bk.fox_blocks(word); assert end==identity
        bk.check_fundamental_identity(word,blocks,end); rels.append(blocks)
    low,high,_=bk.build_bases(rels,bn.adjacent_generators()); assert len(low)==len(high)==296
    pivots=sorted(low); free=[i for i in range(bk.D) if i not in set(pivots)]
    n=len(free); assert n==1579
    fi={a:i for i,a in enumerate(free)}; cyc=(1,2,3,4,0)
    acts=[bn.quotient_action((cyc,bk.IDENTITY),free,fi,low,pivots),
          bn.quotient_action((bk.IDENTITY,cyc),free,fi,low,pivots)]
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
        den_rank=len(den_basis); selected=[]
        for c in F[i,j]:
          if bt.insert_basis(den_basis,c): selected.append(c)
        assert len(selected)==dims[i,j]-den_rank
        blocks.append({'cell':(i,j),'den':den_vectors,'selected':selected})
    vectors=[]; bycell={}
    for block in blocks:
      cell=block['cell']; bycell[cell]=[]
      for v in block['selected']:
        bycell[cell].append(len(vectors)); vectors.append(v)
    assert len(vectors)==n
    for k,v in enumerate(vectors): assert bt.insert_with_coordinates(global_echelon,v,k)
    assert len(global_echelon)==n
    xcoord=[bt.coordinates(global_echelon,bs.apply_power(xcols,v,1)) for v in vectors]
    ycoord=[bt.coordinates(global_echelon,bs.apply_power(ycols,v,1)) for v in vectors]

    # First reconstruct the maximal locally liftable subspace K_ij in every cell.
    local={}
    for block in blocks:
      i,j=block['cell']; target_x=(i+1,j); target_y=(i,j+1)
      allowed_x=set(bycell.get(target_x,[])); allowed_y=set(bycell.get(target_y,[]))
      forbidden_x=[r for r in range(n) if r not in allowed_x]
      forbidden_y=[r for r in range(n) if r not in allowed_y]
      correction_basis={}
      for w in block['den']:
        xc=bt.coordinates(global_echelon,bs.apply_power(xcols,w,1))
        yc=bt.coordinates(global_echelon,bs.apply_power(ycols,w,1))
        bt.insert_basis(correction_basis,obstruction(xc,yc,forbidden_x,forbidden_y,n))
      source_columns=[]
      for gidx in bycell[(i,j)]:
        obs=obstruction(xcoord[gidx],ycoord[gidx],forbidden_x,forbidden_y,n)
        source_columns.append(reduce_mod(correction_basis,obs))
      kernel,obstruction_rank=kernel_from_columns(source_columns)
      assert len(kernel)==len(bycell[(i,j)])-obstruction_rank
      local[(i,j)]={'kernel':kernel,'dimension':len(kernel),'obstruction_rank':obstruction_rank,
                    'correction_rank':len(correction_basis),'source_indices':bycell[(i,j)]}

    # Then test whether x and y send K_ij into the corresponding K target.
    results=[]; total_k=total_compatible=total_xrank=total_yrank=0
    for i in range(5):
      for j in range(5):
        cell=(i,j); data=local[cell]; kdim=data['dimension']
        tx=(i+1,j); ty=(i,j+1)
        xindices=bycell.get(tx,[]); yindices=bycell.get(ty,[])
        xloc={g:k for k,g in enumerate(xindices)}; yloc={g:k for k,g in enumerate(yindices)}
        xK={}
        for rel in local.get(tx,{}).get('kernel',[]):
          bt.insert_basis(xK,rel)
        yK={}
        for rel in local.get(ty,{}).get('kernel',[]):
          bt.insert_basis(yK,rel)
        xres_basis={}; yres_basis={}; pair_basis={}
        for rel in data['kernel']:
          xv={}; yv={}
          for local_idx,coef in rel.items():
            gidx=data['source_indices'][local_idx]
            for g,val in xcoord[gidx].items():
              if g in xloc:
                z=(xv.get(xloc[g],0)+coef*val)%P
                if z: xv[xloc[g]]=z
                elif xloc[g] in xv: del xv[xloc[g]]
            for g,val in ycoord[gidx].items():
              if g in yloc:
                z=(yv.get(yloc[g],0)+coef*val)%P
                if z: yv[yloc[g]]=z
                elif yloc[g] in yv: del yv[yloc[g]]
          xr=reduce_mod(xK,xv); yr=reduce_mod(yK,yv)
          bt.insert_basis(xres_basis,xr); bt.insert_basis(yres_basis,yr)
          pair={k:v for k,v in xr.items()}
          pair.update({len(xindices)+k:v for k,v in yr.items()})
          bt.insert_basis(pair_basis,pair)
        xrank=len(xres_basis); yrank=len(yres_basis); pairrank=len(pair_basis)
        compatible=kdim-pairrank
        assert compatible>=0
        total_k+=kdim; total_compatible+=compatible
        total_xrank+=xrank; total_yrank+=yrank
        results.append({'cell':[i,j],'local_liftable_dimension':kdim,
          'x_image_obstruction_rank_mod_K_target':xrank,
          'y_image_obstruction_rank_mod_K_target':yrank,
          'paired_compatibility_obstruction_rank':pairrank,
          'maximal_subspace_compatible_with_both_actions':compatible,
          'x_target_liftable_dimension':local.get(tx,{}).get('dimension',0),
          'y_target_liftable_dimension':local.get(ty,{}).get('dimension',0)})
    result={'stage':'583-BW','field':'F5','basis_dimension':n,
      'sum_local_liftable_dimensions':total_k,
      'sum_maximal_simultaneously_compatible_dimensions':total_compatible,
      'sum_x_obstruction_ranks':total_xrank,'sum_y_obstruction_ranks':total_yrank,
      'criterion':'K_ij is the kernel of the paired (x,y) forbidden-coordinate obstruction modulo corrections in D_ij, with the BS/BT target splitting fixed. For each cell, the induced associated-graded maps x:G_ij->G_(i+1,j) and y:G_ij->G_(i,j+1) are tested on K_ij modulo K at the target. The paired rank is the rank of K_ij -> (G_x/K_x) direct-sum (G_y/K_y); its kernel is the largest subspace of K_ij whose two outgoing images both land in the corresponding target liftable subspaces. This is a compatibility test for the fixed splitting, not a proof of existence or nonexistence of a global gauge U.',
      'cells':results,'input_sha256':hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()}
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__': main()
