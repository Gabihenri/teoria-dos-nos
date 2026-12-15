import json,re
from pathlib import Path
lines=Path("stage583ap_scaling.txt").read_text().splitlines()
pat=re.compile(r"SCALE N=(\d+) prefix_keys=(\d+) postings=(\d+) key_bytes=(\d+) posting_bytes=(\d+) bucket_object_bytes=(\d+) rss_before_kib=(\d+) rss_after_kib=(\d+) rss_delta_kib=(-?\d+) process_peak_rss_kib=(\d+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines:
 m=pat.fullmatch(line);assert m,line
 n,keys,posts,kb,pb,ob,before,after,delta,peak=map(int,m.groups()[:10]);sec=float(m.group(11))
 assert n==[5000,10000,25000,50000][len(rows)] and keys>0 and posts>=n and pb==posts*4 and ob==keys*8*24 and before>0 and after>0 and delta==after-before and peak>0 and sec>0
 rows.append({"words":n,"prefix_keys":keys,"postings":posts,"key_bytes":kb,"posting_bytes":pb,"bucket_object_bytes":ob,"rss_before_index_kib":before,"rss_after_index_kib":after,"rss_delta_kib":delta,"process_peak_rss_kib":peak,"elapsed_seconds":sec})
assert len(rows)==4
out={"stage":"583-AP","status":"correct_prefix_trie_memory_scaling","domain":{"C_size":1123,"D2_full_size":1258837},"representation":"unordered_map from each D2 prefix to eight next-symbol/end posting vectors. RSS delta is measured after D2 construction and after index construction; process peak includes the D2 builder's earlier high-water mark.","scales":rows,"summary":{"full_D2_index_built":False,"full_D2_index_rss_measured":False},"limitations":["Each scale uses a lexicographic prefix of D2, not a random sample.","RSS delta includes allocator effects but is measured after D2 generation; full D2 scale not tested.","No C^6 membership conclusion."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583ap_scaling.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
