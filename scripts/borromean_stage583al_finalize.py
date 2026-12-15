import json,re
from pathlib import Path
lines=Path("stage583al_compact.txt").read_text().splitlines()
assert lines[0]=="META C=1123 D2=1258837 targets=3"
pat=re.compile(r"SCALE N=(\d+) records=(\d+) unique_keys=(\d+) key_bytes=(\d+) payload_bytes=(\d+) max_bucket=(\d+) p50_bucket=(\d+) p95_bucket=(\d+) p99_bucket=(\d+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:5]:
 m=pat.fullmatch(line);assert m,line
 n,rec,uniq,kb,pb,mx,p50,p95,p99=map(int,m.groups()[:9]);sec=float(m.group(10))
 assert n==[5000,10000,25000,50000][len(rows)] and rec>=uniq>0 and pb==kb+4*rec and mx>0 and p50>0 and p95>=p50 and p99>=p95 and sec>0
 rows.append({"words":n,"records":rec,"unique_keys":uniq,"key_bytes":kb,"payload_bytes":pb,"max_bucket":mx,"bucket_p50":p50,"bucket_p95":p95,"bucket_p99":p99,"elapsed_seconds":sec})
assert len(rows)==4
m=re.fullmatch(r"POSITIVE_CONTROL indexed_D2=(\d+) p_id=(\d+) r_id=(\d+) q_id=(\d+) target_length=(\d+) expected_q_found=(yes|no) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no)",lines[5]);assert m,lines[5]
N,p,r,q,L,found,brute,idx,exact=m.groups();assert (int(N),int(p),int(r),int(q))==(2500,1,2,3) and found==exact=="yes" and int(brute)==int(idx)>0
out={"stage":"583-AL","status":"compact_target_specific_index_benchmark","domain":{"C_size":1123,"D2_full_size":1258837},"index":"One record per target and (r,l): precompute the exact LCP h of inverse(r[l:]) with the fixed target and its next symbol/end sentinel. Query enumerates h and mismatching next symbols; then rechecks maximal boundary cancellation and exact complement length.","scales":rows,"positive_control":{"indexed_D2":int(N),"p_id":int(p),"r_id":int(r),"q_id":int(q),"target_length":int(L),"expected_q_found":True,"brute_candidates":int(brute),"indexed_candidates":int(idx),"exact_candidate_set_equality":True},"limitations":["Scale measurements cover lexicographic prefixes only.","Payload bytes exclude allocator, object, vector and sorting overhead.","Positive control is a synthetic target on a 2,500-word restricted domain.","No full D2 index or C^6 membership conclusion."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583al_compact.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
