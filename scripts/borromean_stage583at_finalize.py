import json,re
from pathlib import Path
lines=Path("stage583at_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2_full=(\d+) indexed_D2=(\d+) prefix_keys=(\d+) postings=(\d+) exhaustive_p=(\d+) targets=(\d+) length_bounded=yes",lines[0]);assert m,lines[0]
c,full,n,keys,posts,np,nt=map(int,m.groups());assert (c,full,n,np,nt)==(1123,1258837,2500,2500,3) and keys>0 and posts>0
pat=re.compile(r"TARGET (\d+) exhaustive_p=(\d+) brute_pairs=(\d+) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:4]:
 x=pat.fullmatch(line);assert x,line
 t,np,pairs,b,i,eq=x.groups()[:6];t,np,pairs,b,i=map(int,(t,np,pairs,b,i));sec=float(x.group(7))
 assert t==len(rows) and np==n and pairs==n*n and b==i and eq=="yes" and sec>0
 rows.append({"target":t,"p_values_exhausted":np,"r_values_per_p":n,"brute_pairs":pairs,"brute_candidates":b,"indexed_candidates":i,"exact_set_equality":True,"elapsed_seconds":sec})
m=re.fullmatch(r"POSITIVE_CONTROL target_length=(\d+) expected_r_id=(\d+) expected_q_id=(\d+) recovered=(yes|no) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no)",lines[4]);assert m,lines[4]
L,rid,q,rec,b,i,eq=m.groups();assert (int(rid),int(q))==(2,3) and rec==eq=="yes" and int(b)==int(i)>0
out={"stage":"583-AT","status":"exhaustive_restricted_index_validation","domain":{"C_size":c,"D2_full_size":full,"indexed_subset":n},"index":{"prefix_keys":keys,"postings":posts,"length_bounded":True},"results":rows,"positive_control":{"target_length":int(L),"known_r_id":int(rid),"known_q_id":int(q),"recovered":True,"exact_set_equality":True},"limitations":["Exhaustive equality is for the first 2,500 lexicographically sorted D2 words only.","No full D2^2 search or C^6 membership conclusion."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583at_restricted_exhaustive.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
