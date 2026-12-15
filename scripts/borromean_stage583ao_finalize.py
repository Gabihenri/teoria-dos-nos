import json,re
from pathlib import Path
lines=Path("stage583ao_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2_full=(\d+) indexed_D2=(\d+) sampled_p=(\d+) targets=(\d+) index_prefix_keys=(\d+) postings=(\d+)",lines[0]);assert m,lines[0]
c,full,n,np,nt,keys,posts=map(int,m.groups());assert (c,full,n,np,nt)==(1123,1258837,2500,16,3) and keys>0 and posts>0
pat=re.compile(r"TARGET (\d+) brute_pairs=(\d+) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:4]:
 x=pat.fullmatch(line);assert x,line
 t,pairs,b,i,eq=x.groups()[:5];t,pairs,b,i=map(int,(t,pairs,b,i));sec=float(x.group(6))
 assert t==len(rows) and pairs==n*np and b==i and eq=="yes" and sec>0
 rows.append({"target":t,"brute_pairs":pairs,"brute_candidates":b,"indexed_candidates":i,"exact_set_equality":True,"elapsed_seconds":sec})
m=re.fullmatch(r"POSITIVE_CONTROL target_length=(\d+) expected_r_id=(\d+) expected_q_id=(\d+) recovered=(yes|no) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no)",lines[4]);assert m,lines[4]
L,rid,q,rec,b,i,eq=m.groups();assert (int(rid),int(q))==(2,3) and rec==eq=="yes" and int(b)==int(i)>0
out={"stage":"583-AO","status":"corrected_prefix_trie_index_prototype","domain":{"C_size":c,"D2_full_size":full,"indexed_subset":n,"p_samples_per_target":np,"targets":nt},"index":{"structure":"For every D2 word, store every prefix and the following symbol/end sentinel. Query uses the boundary-cancellation prefix followed by the target suffix prefix, with exact maximal-cancellation and complement-length rechecks.","prefix_keys":keys,"postings":posts},"results":rows,"positive_control":{"target_length":int(L),"known_r_id":int(rid),"known_q_id":int(q),"recovered":True,"brute_candidates":int(b),"indexed_candidates":int(i),"exact_set_equality":True},"limitations":["Index and brute-force comparison are restricted to the first 2,500 lexicographically sorted D2 words.","Only 16 p samples per target were tested.","No full D2 six-cell search or C^6 membership conclusion."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583ao_prefix_index.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
