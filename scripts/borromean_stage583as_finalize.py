import json,re
from pathlib import Path
lines=Path("stage583as_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) prefix_keys=(\d+) postings=(\d+) sample_p=(\d+) brute_p=(\d+) targets=(\d+) length_bounded=yes",lines[0]);assert m,lines[0]
c,d,keys,posts,np,bp,nt=map(int,m.groups());assert (c,d,np,bp,nt)==(1123,1258837,256,8,3) and keys>0 and posts>0
pat=re.compile(r"TARGET (\d+) sample_queries=(\d+) brute_pairs=(\d+) brute_candidates=(\d+) indexed_candidates_256p=(\d+) exact_match_on_brute_subset=(yes|no) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:4]:
 x=pat.fullmatch(line);assert x,line
 t,nq,pairs,bc,ic,eq=x.groups()[:6];t,nq,pairs,bc,ic=map(int,(t,nq,pairs,bc,ic));sec=float(x.group(7))
 assert t==len(rows) and nq==256 and pairs==bp*d and bc<=pairs and ic>=0 and eq=="yes" and sec>0
 rows.append({"target":t,"indexed_queries":nq,"brute_pairs_for_8_queries":pairs,"brute_candidates_for_8_queries":bc,"indexed_candidates_for_256_queries":ic,"exact_set_equality_for_8_queries":True,"elapsed_seconds":sec})
m=re.fullmatch(r"POSITIVE_CONTROL target_length=(\d+) expected_r_id=(\d+) expected_q_id=(\d+) recovered=(yes|no) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no)",lines[4]);assert m,lines[4]
L,rid,q,rec,b,i,eq=m.groups();assert (int(rid),int(q))==(2,3) and rec==eq=="yes" and int(b)==int(i)>0
out={"stage":"583-AS","status":"full_index_optimized_query_benchmark","domain":{"C_size":c,"D2_size":d},"index":{"prefix_keys":keys,"postings":posts,"postings_sorted_by_word_length":True,"optimization":"One hash lookup per prefix, then scan only permitted next-symbol buckets."},"results":rows,"positive_control":{"target_length":int(L),"known_r_id":int(rid),"known_q_id":int(q),"recovered":True,"exact_set_equality":True},"limitations":["256 p queries per target; brute-force equality checked on first eight only.","No exhaustive D2^2 search or C^6 membership conclusion."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583as_optimized_query.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
