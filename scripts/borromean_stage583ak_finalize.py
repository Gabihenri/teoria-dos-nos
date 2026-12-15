import json,re
from pathlib import Path
lines=Path("stage583ak_scaling.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) representation=(.+)",lines[0]);assert m and int(m.group(1))==1123 and int(m.group(2))==1258837
pat=re.compile(r"SCALE N=(\d+) records=(\d+) unique_keys=(\d+) key_bytes=(\d+) payload_bytes=(\d+) max_bucket=(\d+) p50_bucket=([0-9.]+) p95_bucket=([0-9.]+) p99_bucket=([0-9.]+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:]:
 x=pat.fullmatch(line);assert x,line
 n,rec,uniq,kb,pb,mx=map(int,x.groups()[:6]);p50,p95,p99,sec=map(float,x.groups()[6:])
 assert n==[5000,10000,25000,50000][len(rows)] and rec>=uniq>0 and kb>0 and pb==kb+4*rec and mx>0 and p50>0 and p95>=p50 and p99>=p95 and sec>0
 rows.append({"words":n,"records":rec,"unique_keys":uniq,"key_bytes":kb,"payload_bytes":pb,"max_bucket":mx,"bucket_p50":p50,"bucket_p95":p95,"bucket_p99":p99,"elapsed_seconds":sec})
assert len(rows)==4
out={"stage":"583-AK","status":"index_scaling_measurement","domain":{"C_size":1123,"D2_full_size":1258837},"representation":"Sorted vector of binary key/posting records; payload_bytes excludes allocator, string-object, vector-capacity and sorting overhead, so it is a strict lower bound on RAM.","scales":rows,"summary":{"full_D2_build_completed":False,"full_D2_memory_measured":False,"index_query_equivalence_revalidated":False},"limitations":["Only prefix subsets of D2 were indexed.","Reported payload bytes are not resident-set size; container overhead and peak sorting memory are additional.","This benchmark does not decide membership in C^6."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ak_scaling.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
