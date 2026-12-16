#!/usr/bin/env python3
"""Stage 583-BY: global coupled first-order gauge support audit over F5."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt
P=5; OUT=ROOT/'certificados/borromean_stage583by_global_gauge_support_f5.json'
CELLS=[(i,j) for i in range(5) for j in range(5)]
def ge(a,b): return a[0]>=b[0] and a[1]>=b[1]
def allowed(name,T,S):
    return T==(S[0]+1,S[1]) if name=='x' else T==(S[0],S[1]+1)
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
    global_echelon={}; bycell={}
    for i,j in CELLS:
      den={}
      for c in F[i+1,j]+F[i,j+1]: bt.insert_basis(den,c)
      chosen=[]
      for c in F[i,j]:
        if bt.insert_basis(den,c): chosen.append(c)
      bycell[(i,j)]=[]
      for v in chosen: bycell[(i,j)].append(len(global_echelon) if False else sum(len(z) for z in bycell.values()))
    # Rebuild actual basis labels and vectors in the same deterministic order.
    vectors=[]; bycell={c:[] for c in CELLS}
    for i,j in CELLS:
      den={}
      for c in F[i+1,j]+F[i,j+1]: bt.insert_basis(den,c)
      for v in F[i,j]:
        if bt.insert_basis(den,v):
          bycell[(i,j)].append(len(vectors)); vectors.append(v)
    assert len(vectors)==n
    echelon={}
    for k,v in enumerate(vectors): assert bt.insert_with_coordinates(echelon,v,k)
    assert len(echelon)==n
    dims={c:len(bycell[c]) for c in CELLS}
    mats={}
    for name,cols in [('x',xcols),('y',ycols)]:
      coord_cols=[bt.coordinates(echelon,bs.apply_power(cols,v,1)) for v in vectors]
      blocks={}
      for S in CELLS:
        for T in CELLS:
          if not ge(T,S) or not dims[T] or not dims[S]: continue
          entries=[]
          for colidx in bycell[S]:
            entries.append({r:coord_cols[colidx][r] for r in bycell[T] if coord_cols[colidx].get(r,0)%P})
          if any(entries): blocks[(T,S)]=entries
      mats[name]=blocks
    results={}
    for name in ('x','y'):
      offsets={}; total=0; pair_count=0
      for T in CELLS:
        for S in CELLS:
          if ge(T,S) and not allowed(name,T,S):
            offsets[(T,S)]=total
            total+=dims[T]*dims[S]; pair_count+=1
      touched=bytearray(total); rhs=bytearray(total); rhs_nnz=0
      # Right-hand side is the current forbidden part of G.
      for (T,S),off in offsets.items():
        block=mats[name].get((T,S),[])
        for sj,col in enumerate(block):
          for ri,t_global in enumerate(bycell[T]):
            if col.get(t_global,0)%P:
              rhs[off+ri*dims[S]+sj]=1; rhs_nnz+=1
      # First commutator term G[T,U] N[U,S].
      for S in CELLS:
        for U in CELLS:
          if U==S or not ge(U,S): continue
          for T in CELLS:
            key=(T,S)
            if key not in offsets or not ge(T,U): continue
            block=mats[name].get((T,U))
            if not block: continue
            off=offsets[key]; ds=dims[S]; tpos={g:i for i,g in enumerate(bycell[T])}
            for u_local in range(dims[U]):
              rows=[tpos[g] for g,v in block[u_local].items() if g in tpos and v%P]
              if not rows: continue
              for sj in range(ds):
                base=off+sj
                for ri in rows: touched[base+ri*ds]=1
      # Second commutator term -N[T,U] G[U,S].
      for T in CELLS:
        for U in CELLS:
          if U==T or not ge(T,U): continue
          for S in CELLS:
            key=(T,S)
            if key not in offsets or not ge(U,S): continue
            block=mats[name].get((U,S))
            if not block: continue
            off=offsets[key]; ds=dims[S]
            # For each source coordinate s, find whether G[U,S] has
            # a nonzero entry in at least one row u; then all target
            # coordinates t couple through N[T,U]_{t,u}.
            active_s=[]
            u_set=set(bycell[U])
            for sj,col in enumerate(block):
              if any((u in u_set and v%P) for u,v in col.items()):
                active_s.append(sj)
            if not active_s: continue
            for ti in range(dims[T]):
              base=off+ti*ds
              for sj in active_s: touched[base+sj]=1
      touched_count=sum(touched)
      unsupported_rhs=sum(1 for i,v in enumerate(rhs) if v and not touched[i])
      results[name]={
       'forbidden_cell_pairs':pair_count,'scalar_equations':total,
       'nonzero_current_rhs_entries':rhs_nnz,'rows_touched_by_some_global_gauge_variable':touched_count,
       'rows_with_no_gauge_coefficient':total-touched_count,
       'nonzero_rhs_entries_in_zero_rows':unsupported_rhs,
       'immediate_conclusion':'INCONSISTENT: a zero row has nonzero right-hand side' if unsupported_rhs else 'No zero-row obstruction detected; full coupled rank/consistency calculation remains necessary.'
      }
    comparable_pairs=sum(1 for T in CELLS for S in CELLS if ge(T,S) and T!=S)
    variables=sum(dims[U]*dims[S] for U in CELLS for S in CELLS if ge(U,S) and U!=S)
    result={'stage':'583-BY','field':'F5','basis_dimension':n,'cell_dimensions':{f'{i},{j}':dims[(i,j)] for i,j in CELLS},
      'gauge_family':'All strictly filtration-raising blocks N[U,S] with U>=S coordinatewise and U!=S; no restriction to immediate covers.',
      'linearized_system':'For both G=X,Y, impose every forbidden comparable block of G + G N - N G to be zero, including blocks currently zero. A single common N is shared by all equations.',
      'global_unknowns':variables,'strictly_comparable_cell_pairs':comparable_pairs,
      'per_generator':results,
      'total_scalar_equations':sum(v['scalar_equations'] for v in results.values()),
      'total_current_rhs_nonzero_entries':sum(v['nonzero_current_rhs_entries'] for v in results.values()),
      'total_rows_without_any_gauge_coefficient':sum(v['rows_with_no_gauge_coefficient'] for v in results.values()),
      'total_nonzero_rhs_in_zero_rows':sum(v['nonzero_rhs_entries_in_zero_rows'] for v in results.values()),
      'interpretation_limit':'This is a global support audit of the single coupled system. A nonzero RHS in a zero-coefficient row certifies inconsistency. Absence of such a row does not prove consistency; it only means that a full exact sparse rank computation is still needed. No blockwise independent variables are introduced.',
      'input_sha256':hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()}
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n'); print(json.dumps(result,sort_keys=True))
if __name__=='__main__': main()
