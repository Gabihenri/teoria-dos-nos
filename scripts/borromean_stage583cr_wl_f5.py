#!/usr/bin/env python3
"""Stage 583-CR: coefficient-labelled bipartite 1-WL refinement."""
import argparse,gzip,hashlib,io,json,time
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def main():
 p=argparse.ArgumentParser();p.add_argument('--equations',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True);p.add_argument('--rounds',type=int,default=3);a=p.parse_args()
 manifest=json.loads(a.equations.with_name(a.equations.name.replace('.jsonl.gz','.manifest.json')).read_text());data=a.equations.read_bytes()
 assert hashlib.sha256(data).hexdigest()==manifest['compressed_jsonl_sha256']
 m=manifest['scalar_rows'];n=manifest['global_shared_columns'];nnz=manifest['coefficient_nonzeros']
 ri=np.empty(nnz,dtype=np.int32);ci=np.empty(nnz,dtype=np.int32);vv=np.empty(nnz,dtype=np.int8);pos=0;rows_seen=0
 with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
  for rows_seen,line in enumerate(f,1):
   obj=json.loads(line)
   for c,v in obj['coefficients']:ri[pos]=rows_seen-1;ci[pos]=c;vv[pos]=v%5;pos+=1
 assert rows_seen==m and pos==nnz
 u=ri.astype(np.int64);v=m+ci.astype(np.int64)
 rr=np.concatenate([u,v]);cc=np.concatenate([v,u]);dd=np.concatenate([vv,vv])
 adj=csr_matrix((dd,(rr,cc)),shape=(m+n,m+n),dtype=np.int8);adj.sum_duplicates();adj.sort_indices();assert adj.nnz==2*nnz
 ncomp,labels=connected_components(adj,directed=False,return_labels=True)
 degree=np.diff(adj.indptr).astype(np.int32)
 colors=np.empty(m+n,dtype=np.int64);colors[:m]=0;colors[m:]=1
 # Canonical initial colors encode bipartite side and degree.
 sig=[(int(colors[i]),int(degree[i])) for i in range(m+n)]
 uniq={s:k for k,s in enumerate(sorted(set(sig)))};colors=np.fromiter((uniq[s] for s in sig),dtype=np.int64,count=len(sig))
 rounds=[];t0=time.time()
 for step in range(1,a.rounds+1):
  signatures=[]
  for i in range(m+n):
   lo,hi=adj.indptr[i],adj.indptr[i+1]
   neigh=tuple(sorted((int(adj.data[k])%5,int(colors[adj.indices[k]])) for k in range(lo,hi)))
   signatures.append((int(i>=m),int(colors[i]),neigh))
  palette=sorted(set(signatures));lut={s:k for k,s in enumerate(palette)}
  new=np.fromiter((lut[s] for s in signatures),dtype=np.int64,count=m+n)
  rounds.append({'round':step,'color_classes':len(palette),'changed_vertices':int(np.count_nonzero(new!=colors))})
  colors=new
 # Component fingerprint: histogram of refined colors, separated by row/column side.
 fp_by_component={}
 for comp in np.unique(labels):
  nodes=np.flatnonzero(labels==comp)
  if len(nodes)<=1:continue
  counts=Counter((int(node>=m),int(colors[node])) for node in nodes)
  fp_by_component[int(comp)]=tuple(sorted((side,color,count) for (side,color),count in counts.items()))
 groups=Counter(fp_by_component.values())
 repeated=[{'component_count':count,'fingerprint_color_classes':len(fp),'row_vertices':sum(v for s,c,v in fp if s==0),'column_vertices':sum(v for s,c,v in fp if s==1),'fingerprint':[[s,c,v] for s,c,v in fp]} for fp,count in groups.items() if count>1]
 repeated.sort(key=lambda x:(-x['component_count'],x['row_vertices']+x['column_vertices']))
 result={'stage':'583-CR-coefficient-labelled-bipartite-1wl','status':'passed','field':'F5','rounds':a.rounds,'source_input_sha256':manifest['source_input_sha256'],'equations_compressed_sha256':manifest['compressed_jsonl_sha256'],'scalar_rows':m,'global_columns':n,'coefficient_nonzeros':nnz,'component_count':int(ncomp),'nontrivial_component_count':len(fp_by_component),'refinement_rounds':rounds,'distinct_component_fingerprints':len(groups),'repeated_fingerprint_classes':len(repeated),'components_in_repeated_fingerprint_classes':sum(x['component_count'] for x in repeated),'largest_repeated_fingerprint_classes':repeated[:100],'interpretation':'Equal coefficient-labelled 1-WL fingerprints mean indistinguishability by this finite refinement only; they do not prove graph isomorphism or matrix equivalence.','scope_limit':'Bipartite incidence graph with edge labels in F5; no canonical graph-isomorphism certificate, no nonlinear conjugacy.'}
 a.output_dir.mkdir(parents=True,exist_ok=True);(a.output_dir/'borromean_stage583cr_wl_f5.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()