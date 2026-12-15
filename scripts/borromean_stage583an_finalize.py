import re,json
from pathlib import Path
lines=Path("stage583an_cpp_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) sampled_p=(\d+) r_per_p=(\d+) targets=(\d+) complement=literal_red\(inv\(red\(p,r\)\),w\)",lines[0]);assert m,lines[0]
c,d,np,nr,nt=map(int,m.groups());assert (c,d,np,nr,nt)==(1123,1258837,32,1258837,3)
m=re.fullmatch(r"CONTROL positive_six_cell=PASS p_id=1 r_id=2 q_id=3 target_length=(\d+) recovered_q_length=(\d+)",lines[1]);assert m and int(m.group(1))>=int(m.group(2))>0
pat=re.compile(r"TARGET (\d+) sampled_checks=(\d+) complements_len_le_32=(\d+) D2_hits=(\d+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[2:5]:
 x=pat.fullmatch(line);assert x,line
 t,pairs,short,hits=map(int,x.groups()[:4]);sec=float(x.group(5))
 assert t==len(rows) and pairs==np*d and short<=pairs and hits<=short and sec>0
 rows.append({"target":t,"sampled_pairs":pairs,"complements_length_le_32":short,"exact_D2_hits":hits,"elapsed_seconds":sec})
assert len(rows)==3
m=re.fullmatch(r"WORK full_pairs_per_target=(\d+) sampled_pairs_per_target=(\d+)",lines[5]);assert m and tuple(map(int,m.groups()))==(d*d,np*d)
out={"stage":"583-AN","status":"corrected_six_cell_sampling","domain":{"C_size":c,"D2_size":d,"sampled_p":np,"all_r_per_p":nr},"complement":"q=red(inv(red(p,r)),w), computed by literal free reduction; this corrects the prior prefix/suffix cancellation error.","positive_control":{"six_cell_factorization_constructed_and_recovered":True,"p_id":1,"r_id":2,"q_id":3},"results":rows,"limitations":["Only 32 p values were sampled; all r values were scanned for each sample.","Zero or nonzero hits in this sample do not decide C^6 membership.","No conclusion about the full normal closure or peripheral/geometric realization."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583an_corrected_six_cell_sampling.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
