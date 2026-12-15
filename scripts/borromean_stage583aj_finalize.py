import json,re
from pathlib import Path
lines=Path("stage583aj_index_validation.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2_full=(\d+) D2_indexed=(\d+) sampled_p=(\d+) targets=(\d+) index_keys=(\d+)",lines[0]);assert m,lines[0]
c,full,n,np,nt,keys=map(int,m.groups());assert (c,full,n,np,nt)==(1123,1258837,2500,16,3) and keys>0
pat=re.compile(r"TARGET (\d+) brute_pairs=(\d+) brute_candidates=(\d+) indexed_candidates=(\d+) index_bucket_hits=(\d+) seconds=([0-9.eE+-]+) exact_match=(yes|no)")
rows=[]
for line in lines[1:]:
 x=pat.fullmatch(line);assert x,line
 t,pairs,brute,idx,hits=map(int,x.groups()[:5]);sec=float(x.group(6))
 assert t==len(rows) and pairs==n*np and brute==idx and sec>0 and x.group(7)=="yes"
 rows.append({"target":t,"brute_pairs":pairs,"brute_candidates":brute,"indexed_candidates":idx,"index_bucket_hits":hits,"elapsed_seconds":sec,"exact_set_equality":True})
assert len(rows)==3
out={"stage":"583-AJ","status":"exact_index_prototype_validated_on_restricted_D2","index":{"key":"(boundary-cancellation length, exact r-prefix, exact LCP length, inverse-suffix prefix, next symbol or end sentinel)","enumeration":"For each p, query all l and all h<=26; for h<26 retrieve every next-symbol bucket unequal to w[h] plus end sentinel; at h=26 retrieve all next-symbol buckets plus end sentinel. Recheck maximal boundary cancellation and exact complement length."},"domain":{"C_size":c,"D2_full_size":full,"indexed_D2_subset":n,"p_samples_per_target":np,"targets":nt,"index_keys":keys},"results":rows,"summary":{"all_indexed_candidate_sets_equal_brute_force":True,"full_D2_six_cell_search_completed":False},"limitations":["The index prototype was validated only on the first 2,500 lexicographically sorted D2 words and 16 p samples.","This result establishes implementation completeness on the restricted test domain only; it does not certify the full D2 index or decide C^6 membership.","Memory and construction cost for the full D2 index have not yet been measured."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583aj_index_validation.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
