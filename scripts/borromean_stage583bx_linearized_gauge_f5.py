#!/usr/bin/env python3
"""Stage 583-BX: blockwise first-order gauge-cancellation tests over F5."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt
P=5; OUT=ROOT/'certificados/borromean_stage583bx_linearized_gauge_f5.json'

def add_scaled(target,source,factor):
    for k,v in source.items():
        z=(target.get(k,0)+factor*v)%P
        if z: target[k]=z
        elif k in target: del target[k]

def insert(basis,vector):
    v={k:x%P for k,x in vector.items() if x%P}
    while v:
        p=min(v)
        if p not in basis:
            inv=pow(v[p],-1,P)
            basis[p]={k:(x*inv)%P for k,x in v.items() if (x*inv)%P}
            return True
        add_scaled(v,basis[p],-v[p])
    return False

def reduce(basis,vector):
    v={k:x%P for k,x in vector.items() if x%P}
    for p in sorted(basis):
        if p in v: add_scaled(v,basis[p],-v[p])
    return v

def cell_order(c): return c[0]*5+c[1]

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
    F={}
    for i in range(6):
      for j in range(6):
        F[i,j]=[bs.apply_power(ycols,bs.apply_power(xcols,{q:1},i),j) for q in range(n)]
    global_echelon={}; labels=[]; vectors=[]; bycell={}
    for i in range(5):
      for j in range(5):
        den={}
        for c in F[i+1,j]+F[i,j+1]: bt.insert_basis(den,c)
        chosen=[]
        for c in F[i,j]:
          if bt.insert_basis(den,c): chosen.append(c)
        cell=(i,j); bycell[cell]=[]
        for v in chosen:
          bycell[cell].append(len(vectors)); vectors.append(v); labels.append(cell)
    assert len(vectors)==n
    for k,v in enumerate(vectors): assert bt.insert_with_coordinates(global_echelon,v,k)
    assert len(global_echelon)==n
    mats={}
    for name,cols in [('x',xcols),('y',ycols)]:
      coords=[bt.coordinates(global_echelon,bs.apply_power(cols,v,1)) for v in vectors]
      blocks={}
      for S,sindices in bycell.items():
        for T,tindices in bycell.items():
          if not sindices or not tindices: continue
          entries=[]
          for col in sindices:
            entries.append({r:coords[col][r] for r in tindices if coords[col].get(r,0)%P})
          if any(entries): blocks[(T,S)]=entries
      mats[name]=blocks
    # Nonzero forbidden blocks from the exact BT matrices.
    arrow=lambda a,b: (b[0]==a[0]+1 and b[1]==a[1]) or (b[0]==a[0] and b[1]==a[1]+1)
    reports=[]
    for name in ('x','y'):
      for (T,S),entries in sorted(mats[name].items(),key=lambda z:(cell_order(z[0][0]),cell_order(z[0][1]))):
        allowed=(T==(S[0]+1,S[1])) if name=='x' else (T==(S[0],S[1]+1))
        if allowed: continue
        tinds=bycell[T]; sinds=bycell[S]
        nr=len(tinds); nc=len(sinds); rhs={}
        for cj,col in enumerate(entries):
          for ri,r_global in enumerate(tinds):
            val=col.get(r_global,0)%P
            if val: rhs[ri*nc+cj]=val
        basis={}; variable_count=0
        # Linearized conjugation: G' = G + G N - N G.
        # N is restricted to immediate cover arrows of the bifiltration.
        for U in bycell:
          if arrow(S,U) and (T,U) in mats[name]:
            block=mats[name][(T,U)]
            uinds=bycell[U]
            # N_{u,s}: column s receives G_{T,U}[:,u].
            for uj,u_global in enumerate(uinds):
              gcol=block[uj]
              for sj in range(nc):
                vec={ri*nc+sj:v for ri,v in enumerate(gcol.values())} if False else {}
                for ri,rv in enumerate(tinds):
                  value=gcol.get(rv,0)%P
                  if value: vec[ri*nc+sj]=value
                if vec: insert(basis,vec); variable_count+=1
        for U in bycell:
          if arrow(U,T) and (U,S) in mats[name]:
            block=mats[name][(U,S)]
            uinds=bycell[U]
            # N_{t,u}: row t receives -G_{U,S}[u,:].
            for ti,t_global in enumerate(tinds):
              for uj,u_global in enumerate(uinds):
                vec={}
                for cj,s_global in enumerate(sinds):
                  value=block[cj].get(u_global,0)%P
                  if value: vec[ti*nc+cj]=(-value)%P
                if vec: insert(basis,vec); variable_count+=1
        residual=reduce(basis,rhs)
        solvable=not residual
        reports.append({'generator':name,'source_cell':list(S),'target_cell':list(T),
          'block_shape':[nr,nc],'current_nonzero_entries':len(rhs),
          'local_cover_gauge_variables_with_nonzero_effect':variable_count,
          'linearized_correction_rank':len(basis),
          'augmented_rank':len(basis)+(0 if solvable else 1),
          'blockwise_first_order_cancellable':solvable,
          'residual_rank_after_corrections':0 if solvable else 1})
    summary={}
    for name in ('x','y'):
      subset=[r for r in reports if r['generator']==name]
      summary[name]={'nonzero_forbidden_blocks':len(subset),
        'blockwise_cancellable':sum(r['blockwise_first_order_cancellable'] for r in subset),
        'blockwise_not_cancellable':sum(not r['blockwise_first_order_cancellable'] for r in subset),
        'total_current_nonzero_entries':sum(r['current_nonzero_entries'] for r in subset),
        'total_local_gauge_variables_with_nonzero_effect':sum(r['local_cover_gauge_variables_with_nonzero_effect'] for r in subset)}
    result={'stage':'583-BX','field':'F5','basis_dimension':n,
      'gauge_family':'N has entries only from a cell to one of its two immediate cover cells (i+1,j) or (i,j+1); U=I+N is filtration-raising and hence nilpotent.',
      'linearization':'(I+N)^(-1) G (I+N) = G + G N - N G modulo terms quadratic in N; this stage tests each currently nonzero forbidden block separately.',
      'important_limit':'Each block is tested with its own local variables. Variables shared by different target blocks are not coupled, and new off-diagonal blocks created elsewhere are not constrained. Thus blockwise solvability is necessary diagnostic information, not a global simultaneous solution or obstruction.',
      'summary':summary,'blocks':reports,
      'input_sha256':hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()}
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__': main()
