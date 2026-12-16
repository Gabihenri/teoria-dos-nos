#!/usr/bin/env python3
"""Stage 583-BZ: certify displacement-triangular structure of the global gauge system."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt
P=5; OUT=ROOT/'certificados/borromean_stage583bz_triangular_gauge_f5.json'
CELLS=[(i,j) for i in range(5) for j in range(5)]
def ge(a,b): return a[0]>=b[0] and a[1]>=b[1]
def disp(T,S): return (T[0]-S[0],T[1]-S[1])
def allowed(name,T,S):
    return T==(S[0]+1,S[1]) if name=='x' else T==(S[0],S[1]+1)
def main():
    rels=[]
    for word in bk.RELATORS:
        blocks,end=bk.fox_blocks(word); assert end==(bk.IDENTITY,bk.IDENTITY)
        bk.check_fundamental_identity(word,blocks,end); rels.append(blocks)
    low,high,_=bk.build_bases(rels,bn.adjacent_generators()); assert len(low)==len(high)==296
    pivots=sorted(low); free=[i for i in range(bk.D) if i not in set(pivots)]
    n=len(free); assert n==1579
    fi={a:i for i,a in enumerate(free)}; cyc=(1,2,3,4,0)
    acts=[bn.quotient_action((cyc,bk.IDENTITY),free,fi,low,pivots),
          bn.quotient_action((bk.IDENTITY,cyc),free,fi,low,pivots)]
    xcols,ycols=(bn.difference_columns(a) for a in acts)
    F={(i,j):[bs.apply_power(ycols,bs.apply_power(xcols,{q:1},i),j) for q in range(n)]
       for i in range(6) for j in range(6)}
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
        coord=[bt.coordinates(echelon,bs.apply_power(cols,v,1)) for v in vectors]
        blocks={}
        for S in CELLS:
            for T in CELLS:
                if ge(T,S) and dims[T] and dims[S]:
                    b=[{r:coord[c][r] for r in bycell[T] if coord[c].get(r,0)%P}
                       for c in bycell[S]]
                    if any(b): blocks[T,S]=b
        mats[name]=blocks
    # A gauge block N[U,S] has displacement dN=U-S. Every nonzero
    # coefficient in an output block (T,S) comes from a G block of
    # positive displacement, hence d_out=dN+d_G and |dN|<|d_out|.
    all_outputs={}
    for name in ('x','y'):
        records=[]
        for T in CELLS:
            for S in CELLS:
                if not ge(T,S) or allowed(name,T,S): continue
                dout=disp(T,S); eqs=dims[T]*dims[S]
                sources=[]
                for U in CELLS:
                    if U!=S and ge(U,S) and (T,U) in mats[name]:
                        dg=disp(T,U); dn=disp(U,S)
                        assert dg!=(0,0) and dn!=(0,0) and dout==(dn[0]+dg[0],dn[1]+dg[1])
                        sources.append({'term':'GN','gauge_source':list(S),'gauge_target':list(U),
                                        'gauge_displacement':list(dn),'operator_displacement':list(dg)})
                    if U!=T and ge(T,U) and (U,S) in mats[name]:
                        dg=disp(U,S); dn=disp(T,U)
                        assert dg!=(0,0) and dn!=(0,0) and dout==(dn[0]+dg[0],dn[1]+dg[1])
                        sources.append({'term':'NG','gauge_source':list(U),'gauge_target':list(T),
                                        'gauge_displacement':list(dn),'operator_displacement':list(dg)})
                records.append({'source':list(S),'target':list(T),'displacement':list(dout),
                                'equations':eqs,'nonzero_operator_blocks':len(sources),
                                'gauge_displacements':sorted({tuple(z['gauge_displacement']) for z in sources})})
        all_outputs[name]=records
    degree={}
    for name,records in all_outputs.items():
        for r in records:
            d=tuple(r['displacement']); key=f'{d[0]},{d[1]}'
            z=degree.setdefault(key,{'displacement':list(d),'x_output_blocks':0,'y_output_blocks':0,
                                     'x_scalar_equations':0,'y_scalar_equations':0,
                                     'x_nonzero_block_incidences':0,'y_nonzero_block_incidences':0})
            z[name+'_output_blocks']+=1; z[name+'_scalar_equations']+=r['equations']
            z[name+'_nonzero_block_incidences']+=r['nonzero_operator_blocks']
    # Variables are grouped by displacement, independent of generator.
    var_degree={}
    for U in CELLS:
        for S in CELLS:
            if ge(U,S) and U!=S:
                d=disp(U,S); key=f'{d[0]},{d[1]}'
                var_degree[key]=var_degree.get(key,0)+dims[U]*dims[S]
    # Verify strict degree-lowering for every actual incidence.
    incidences=0
    for name,records in all_outputs.items():
        for r in records:
            dout=r['displacement']
            for gd in r['gauge_displacements']:
                assert sum(gd)<sum(dout), (name,r,gd)
                incidences+=1
    result={'stage':'583-BZ','field':'F5','basis_dimension':n,
      'cell_dimensions':{f'{i},{j}':dims[(i,j)] for i,j in CELLS},
      'global_gauge_unknowns':sum(var_degree.values()),
      'gauge_variables_by_displacement':var_degree,
      'output_equations_by_displacement':degree,
      'output_block_counts':{name:len(records) for name,records in all_outputs.items()},
      'actual_gauge_operator_block_incidences':sum(r['nonzero_operator_blocks'] for records in all_outputs.values() for r in records),\n      'distinct_gauge_displacement_checks':incidences,
      'structural_certificate':'Every nonzero coefficient in the commutator equations has displacement d_out=d_N+d_G with d_G nonzero and coordinatewise nonnegative. Therefore |d_N|_1<|d_out|_1. Ordering by total displacement makes the global coupled coefficient matrix strictly block-triangular in displacement: equations at degree q involve only gauge variables of degrees <q. The same N variables remain shared across X and Y.',
      'scope_limit':'This establishes a graded dependency structure, not consistency or a rank value. The next computation must propagate affine solution spaces degree by degree, preserving shared variables across both operators.',
      'input_sha256':hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()}
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__': main()
