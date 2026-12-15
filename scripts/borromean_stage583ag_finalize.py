import json,re
from pathlib import Path
lines=Path("stage583ag_benchmark.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) sampled_p=(\d+) r_per_p=(\d+) targets=(\d+)",lines[0]);assert m,lines[0]
c,d,s,r,n=map(int,m.groups());assert (c,d,s,r,n)==(1123,1258837,32,1258837,3)
pat=re.compile(r"TARGET (\d+) sampled_checks=(\d+) complements_len_le_32=(\d+) D2_hits=(\d+) seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:4]:
 x=pat.fullmatch(line);assert x,line
 t,ch,short,hits,sec=x.groups();t,ch,short,hits=int(t),int(ch),int(short),int(hits);sec=float(sec)
 assert t==len(rows) and ch==s*d and 0<=short<=ch and 0<=hits<=short and sec>0
 rows.append({"target":t,"sampled_checks":ch,"complements_length_at_most_32":short,"exact_D2_hits":hits,"elapsed_seconds":sec})
w=re.fullmatch(r"WORK full_pairs_per_target=(\d+) sampled_pairs_per_target=(\d+)",lines[4]);assert w
full,sampled=map(int,w.groups());assert full==d*d and sampled==s*d
ratio=full/sampled
out={"stage":"583-AG","status":"deterministic_six_cell_feasibility_benchmark","domain":{"C_size":c,"D2_size":d,"six_cell_factorization":"w=p*r*q with p,r,q in D2"},"sampling":{"method":"32 evenly spaced lexicographic p values; for each sampled p, scan every r in D2; compute q=red((p*r)^-1*w), retain only |q|<=32 and test exact D2 membership","sampled_pairs_per_target":sampled,"full_pairs_per_target":full,"linear_extrapolation_factor":ratio},"results":rows,"summary":{"full_search_feasible_by_naive_pair_scan":False,"decision":"benchmark only; no six-cell membership decision"},"limitations":["The sampled p values do not cover all D2, so zero hits do not prove absence in C^6.","A positive sampled hit must be reconstructed into three two-cell blocks and then six individual C cells before it can count as a witness.","No conclusion about the full normal closure or peripheral/geometric realization follows."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ag_six_cell_feasibility.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"summary":out["summary"],"sampling":out["sampling"],"results":rows},indent=2))
