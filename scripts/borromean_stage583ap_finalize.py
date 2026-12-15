import json,re
from pathlib import Path
lines=Path("stage583ap_scaling.txt").read_text().splitlines()
pat=re.compile(r"SCALE N=(\d+) prefix_keys=(\d+) postings=(\d+) key_bytes=(\d+) posting_bytes=(\d+) bucket_object_bytes=(\d+) peak_rss_kib=(\d+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines:
 m=pat.fullmatch(line);assert m,line
 n,keys,posts,kb,pb,ob,rss=map(int,m.groups()[:7]);sec=float(m.group(8))
 assert n==[5000,10000,25000,50000][len(rows)] and keys>0 and posts>=n and pb==posts*4 and ob==keys*8*24 and rss>0 and sec>0
 rows.append({"words":n,"prefix_keys":keys,"postings":posts,"key_bytes":kb,"posting_bytes":pb,"bucket_object_bytes":ob,"peak_rss_kib":rss,"elapsed_seconds":sec})
assert len(rows)==4
out={"stage":"583-AP","status":"correct_prefix_trie_memory_scaling","domain":{"C_size":1123,"D2_full_size":1258837},"representation":"unordered_map from each D2 prefix to eight next-symbol/end posting vectors. Peak RSS is measured per isolated process; object bytes exclude allocator/hash-table overhead.","scales":rows,"summary":{"full_D2_index_built":False,"full_D2_peak_rss_measured":False},"limitations":["Each scale uses a lexicographic prefix of D2, not a random sample.","No full D2 index build or C^6 membership decision."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583ap_scaling.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
