import hashlib,json,re
from pathlib import Path
manifest=json.loads(Path("stage583ab_source_manifest.json").read_text())
assert hashlib.sha256(Path("stage583ab_targets.txt").read_bytes()).hexdigest()==manifest["targets_input_sha256"]
lines=Path("stage583ae_benchmark.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) D2_raw=(\d+) sample_stride=(\d+) sampled_D2=(\d+) centers=(\d+) representatives=(\d+)",lines[0]);assert m,lines[0]
C,D2,raw,stride,sampled,centers,reps=map(int,m.groups())
assert (C,D2,raw,stride,centers,reps)==(1123,1258837,1123**2,100,1123,15)
pat=re.compile(r"SAMPLE target=(\d+) examined=(\d+) q_length_le32=(\d+) exact_D2_hits=(\d+) seconds=([0-9.eE+-]+) estimated_full_seconds=([0-9.eE+-]+)")
rows=[]
for line in lines[1:]:
 x=pat.fullmatch(line);assert x,line
 t,n,q,h,sec,est=x.groups();t,n,q,h=int(t),int(n),int(q),int(h);sec,est=float(sec),float(est)
 assert n==sampled*centers and q<=n and h<=q and sec>0 and est>0
 rows.append({"representative_index":t,"sampled_pair_checks":n,"complements_length_le_32":q,"exact_D2_hits":h,"sample_seconds":sec,"estimated_full_scan_seconds":est})
assert [x["representative_index"] for x in rows]==[0,7,14]
assert lines[-2]=="CONTROL positive_five_cell=PASS negative_length_129=PASS"
w=re.fullmatch(r"WORK sampled_checks=(\d+) full_checks_per_target=(\d+) full_checks_45_targets=(\d+)",lines[-1]);assert w,lines[-1]
sampled_checks,per,all45=map(int,w.groups())
assert per==D2*C and all45==D2*C*45 and sampled_checks==sum(x["sampled_pair_checks"] for x in rows)
out={"stage":"583-AE","status":"feasibility_benchmark_only","domain":{"C_size":C,"D2_size":D2,"D2_raw_pairs":raw,"max_cell_length":16,"max_D2_word_length":32},
"decomposition":"w = p*c*q, p,q in D2, c in C; exact complement q=red((p*c)^-1*w) and exact hash membership in D2",
"sampling":{"stride":stride,"representatives":[0,7,14],"results":rows},
"work":{"sampled_pair_checks":sampled_checks,"full_checks_per_target":per,"full_checks_all_45":all45},
"controls":{"synthetic_five_cell_factorization":"pass","length_129_impossibility":"pass"},
"interpretation":"No membership claim is made for the 45 target words. The sample estimates cost only; it is not an exhaustive C^5 search.",
"limitations":["A full scan tests D2_size*C_size center/prefix pairs per target.","Sampling the sorted D2 list does not certify absence of a factorization.","The 45-target full scan is not executed in this feasibility stage."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ae_five_cell_feasibility.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"status":out["status"],"full_checks_per_target":per,"full_checks_45":all45,"sample_results":rows},indent=2))
