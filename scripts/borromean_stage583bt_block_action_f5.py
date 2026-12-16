#!/usr/bin/env python3
"""Stage 583-BT: block action matrices in the certified complement basis."""
import hashlib, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
P=5
OUT=ROOT/'certificados/borromean_stage583bt_block_action_f5.json'
def add_scaled(target,source,factor):
    for k,v in source.items():
        z=(target.get(k,0)+factor*v)%P
        if z: target[k]=z
        elif k in target: del target[k]
def insert_basis(basis,vector):
    v={k:x%P for k,x in vector.items() if x%P}
    while v:
        p=min(v)
        if p not in basis:
            inv=pow(v[p],-1,P); basis[p]={k:(x*inv)%P for k,x in v.items() if (x*inv)%P}; return True
        add_scaled(v,basis[p],-v[p])
    return False
def insert_with_coordinates(echelon,vector,index):
    v={k:x%P for k,x in vector.items() if x%P}; coeff={index:1}
    while v:
        p=min(v)
        if p not in echelon:
            inv=pow(v[p],-1,P)
            echelon[p]=({k:(x*inv)%P for k,x in v.items() if (x*inv)%P},{k:(x*inv)%P for k,x in coeff.items() if (x*inv)%P})
            return True
        ev,ec=echelon[p]; factor=v[p]; add_scaled(v,ev,-factor); add_scaled(coeff,ec,-factor)
    return False
def coordinates(echelon,vector):
    v={k:x%P for k,x in vector.items() if x%P}; coeff={}
    while v:
        p=min(v)
        if p not in echelon: raise AssertionError('image escaped the global complement span')
        ev,ec=echelon[p]; factor=v[p]; add_scaled(v,ev,-factor); add_scaled(coeff,ec,factor)
    return coeff
def rank(columns):
    b={}
    for c in columns: insert_basis(b,c)
    return len(b)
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
        F[i,j]=cols; dims[i,j]=rank(cols)
    global_echelon={}; blocks=[]
    for i in range(5):
      for j in range(5):
        den={}
        for c in F[i+1,j]+F[i,j+1]: insert_basis(den,c)
        selected=[]
        for c in F[i,j]:
          if insert_basis(den,c): selected.append(c)
        assert len(selected)==dims[i,j]-rank(F[i+1,j]+F[i,j+1])
        blocks.append({'cell':[i,j],'vectors':selected})
    vectors=[]; labels=[]
    for block in blocks:
      for v in block['vectors']: vectors.append(v); labels.append(tuple(block['cell']))
    assert len(vectors)==n
    for k,v in enumerate(vectors): assert insert_with_coordinates(global_echelon,v,k)
    assert len(global_echelon)==n
    bycell={cell:[k for k,c in enumerate(labels) if c==cell] for cell in [(i,j) for i in range(5) for j in range(5)]}
    actions={}
    for name,cols in [('x',xcols),('y',ycols)]:
      coord_cols=[coordinates(global_echelon,bs.apply_power(cols,v,1)) for v in vectors]
      violations=[]; nonzero=[]; block_ranks=[]; total_nnz=0
      for s_cell,s_indices in bycell.items():
        si,sj=s_cell
        for t_cell,t_indices in bycell.items():
          ti,tj=t_cell; sub=[]; nnz=0
          for colidx in s_indices:
            col={r:coord_cols[colidx][r] for r in t_indices if r in coord_cols[colidx] and coord_cols[colidx][r]%P}
            nnz+=len(col); sub.append(col)
          rnk=rank(sub); total_nnz+=nnz
          if rnk: block_ranks.append({'source':list(s_cell),'target':list(t_cell),'rank':rnk,'nonzero_entries':nnz})
          if nnz: nonzero.append({'source':list(s_cell),'target':list(t_cell),'rank':rnk,'nonzero_entries':nnz})
          allowed=(ti>=si+1 and tj>=sj) if name=='x' else (ti>=si and tj>=sj+1)
          if nnz and not allowed: violations.append({'source':list(s_cell),'target':list(t_cell),'nonzero_entries':nnz})
      assert not violations, f'{name} violates expected bifiltration support: {violations[:3]}'
      actions[name]={'nonzero_block_count':len(nonzero),'block_rank_profile':block_ranks,'total_nonzero_matrix_entries':total_nnz,'filtration_support_violations':violations}
    result={'stage':'583-BT','field':'F5','basis_dimension':n,'basis_cells':{f'{i},{j}':len(bycell[(i,j)]) for i in range(5) for j in range(5)},'global_basis_rank':len(global_echelon),'actions':actions,'input_sha256':hashlib.sha256(bk.INPUT.read_bytes()).hexdigest(),'interpretation':'The coordinate matrices are computed in the explicit global vector-space basis certified in Stage 583-BS. The support assertions test x(C_ij) subset F_(i+1,j) and y(C_ij) subset F_(i,j+1). Nonzero block ranks describe extensions between chosen vector-space complements; they do not by themselves identify indecomposable H-modules.'}
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n'); print(json.dumps(result,sort_keys=True))
if __name__=='__main__': main()
