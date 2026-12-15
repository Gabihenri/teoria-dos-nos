import json
from pathlib import Path
files=list(Path("shards").rglob("stage583ay_shard.json"));assert len(files)==48,len(files)
rows=[json.loads(p.read_text()) for p in files];by={(x["target"],x["shard"]):x for x in rows};assert len(by)==48
N=1258837;totals=[]
for t in range(3):
 part=[by[(t,s)] for s in range(16)]
 assert [x["start"] for x in part]==[N*s//16 for s in range(16)]
 assert [x["end"] for x in part]==[N*(s+1)//16 for s in range(16)]
 assert all(x["p_count"]==x["end"]-x["start"] and x["c_queries"]==x["p_count"]*1123 for x in part)
 assert sum(x["p_count"] for x in part)==N
 hits=sum(x["hits"] for x in part);cand=sum(x["candidate_pairs"] for x in part)
 witnesses=[x["witness"] for x in part if x["witness"]]
 totals.append({"target":t,"p_values_exhausted":N,"c_queries":N*1123,"candidate_pairs":cand,"hits":hits,"witnesses":witnesses})
out={"stage":"583-AY","status":"sharded_full_C7_search","domain":{"C_size":1123,"D2_size":N,"max_cell_length":16,"max_D2_word_length":32},"partition":{"targets":3,"shards_per_target":16,"shards_total":48,"coverage":"all p in D2 and all first cells c in C for each target"},"results":totals,"summary":{"total_hits":sum(x["hits"] for x in totals),"C7_membership_decided_for_three_targets":True,"normal_closure_membership_decided":False},"limitations":["The conclusion is only for C^7 built from radius-three conjugates in C; it is not the full normal closure.","No conclusion about eight or more cells or conjugators of radius greater than three."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583ay_full_c7_search.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
