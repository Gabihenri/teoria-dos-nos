import json,re
from pathlib import Path
lines=Path("stage583aq_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2_full=(\d+) indexed_D2=(\d+) sampled_p=(\d+) targets=(\d+) index_prefix_keys=(\d+) postings=(\d+)",lines[0]);assert m,lines[0]
c,full,n,np,nt,keys,posts=map(int,m.groups());assert (c,full,n,np,nt)==(1123,1258837,1258837,4,3) and keys>0 and posts>0
pat=re.compile(r"TARGET (\d+) brute_pairs=(\d+) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:4]:
 x=pat.fullmatch(line);assert x,line
 t,pairs,b,i,eq=x.groups()[:5];t,pairs,b,i=map(int,(t,pairs,b,i));sec=float(x.group(6))
 assert t==len(rows) and pairs==n*np and b==i and eq=="yes" and sec>0
 rows.append({"target":t,"brute_pairs":pairs,"brute_candidates":b,"indexed_candidates":i,"exact_set_equality":True,"elapsed_seconds":sec})
m=re.fullmatch(r"POSITIVE_CONTROL target_length=(\d+) expected_r_id=(\d+) expected_q_id=(\d+) recovered=(yes|no) brute_candidates=(\d+) indexed_candidates=(\d+) exact_match=(yes|no)",lines[4]);assert m,lines[4]
L,rid,q,rec,b,i,eq=m.groups();assert (int(rid),int(q))==(2,3) and rec==eq=="yes" and int(b)==int(i)>0
time_text=Path("stage583aq_time.txt").read_text()
peak=re.search(r"Maximum resident set size \\(kbytes\\): (\\d+)",time_text)
wall=re.search(r"Elapsed \\(wall clock\\) time \\(h:mm:ss or m:ss\\): ([0-9:.]+)",time_text)
assert peak and wall,time_text
out={"stage":"583-AQ","status":"full_D2_prefix_index_built_and_sample_validated","memory":{"peak_rss_kib":int(peak.group(1)),"elapsed_wall_clock":wall.group(1)},"domain":{"C_size":c,"D2_full_size":full,"indexed_D2":n,"p_samples_per_target":np,"targets":nt},"index":{"prefix_keys":keys,"postings":posts},"results":rows,"positive_control":{"target_length":int(L),"known_r_id":int(rid),"known_q_id":int(q),"recovered":True,"exact_set_equality":True},"limitations":["Full D2 index construction completed, but query validation used only four p values per target.","No exhaustive D2^2 search or C^6 membership conclusion."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583aq_full_index.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
