import hashlib,json,re
from pathlib import Path
manifest=json.loads(Path("stage583ae_target_manifest.json").read_text())
input_path=Path("stage583ae_targets.txt")
assert hashlib.sha256(input_path.read_bytes()).hexdigest()==manifest["targets_sha256"]
raw=input_path.read_text().splitlines()
assert raw[0]=="3"
parsed=[]
for line in raw[1:]:
 p=list(map(int,line.split()));assert p[3]==26 and len(p)==30
 parsed.append({"pattern_index":p[0],"candidate_index_in_stage582":p[1],"missing_relator_index":p[2],"target_word":p[4:]})
assert len(parsed)==3
for got,expected in zip(parsed,manifest["distinct_representatives"]):
 assert got=={k:expected[k] for k in got}
lines=Path("stage583ae_benchmark.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) D2_raw=(\d+) sample_stride=(\d+) sampled_D2=(\d+) centers=(\d+) representatives=(\d+)",lines[0]);assert m,lines[0]
C,D2,rawpairs,stride,sampled,centers,reps=map(int,m.groups())
assert (C,D2,rawpairs,stride,sampled,centers,reps)==(1123,1258837,1123**2,100,12589,1123,3)
pat=re.compile(r"SAMPLE target=(\d+) examined=(\d+) q_length_le32=(\d+) exact_D2_hits=(\d+) seconds=([0-9.eE+-]+) estimated_full_seconds=([0-9.eE+-]+)")
rows=[]
for line in [z for z in lines if z.startswith("SAMPLE ")]:
 x=pat.fullmatch(line);assert x,line
 t,n,q,h,sec,est=x.groups();t,n,q,h=int(t),int(n),int(q),int(h);sec,est=float(sec),float(est)
 assert n==sampled*centers and q<=n and h<=q and sec>0 and est>0
 rows.append({"representative_index":t,"pattern_index":parsed[t]["pattern_index"],"sampled_pair_checks":n,
  "complements_length_le_32":q,"exact_D2_hits":h,"sample_seconds":sec,"estimated_full_scan_seconds":est})
assert [x["representative_index"] for x in rows]==[0,1,2]
assert lines[-2]=="CONTROL positive_five_cell=PASS negative_length_129=PASS"
w=re.fullmatch(r"WORK sampled_checks=(\d+) full_checks_per_target=(\d+) full_checks_45_targets=(\d+)",lines[-1]);assert w,lines[-1]
sampled_checks,per,all45=map(int,w.groups())
assert per==D2*C and all45==D2*C*45 and sampled_checks==sum(x["sampled_pair_checks"] for x in rows)
out={"stage":"583-AE","status":"feasibility_benchmark_only",
 "target_reduction":{"source_artifact_id":manifest["source_artifact_id"],"original_rows":45,"distinct_words":3,
  "rows_per_pattern":manifest["rows_per_pattern"],"representatives":parsed,"targets_sha256":manifest["targets_sha256"]},
 "domain":{"C_size":C,"D2_size":D2,"D2_raw_pairs":rawpairs,"max_cell_length":16,"max_D2_word_length":32},
 "decomposition":"w = p*c*q, p,q in D2, c in C; exact complement q=red((p*c)^-1*w) and exact hash membership in D2",
 "sampling":{"stride":stride,"representatives":[0,1,2],"results":rows},
 "work":{"sampled_pair_checks":sampled_checks,"full_checks_per_target":per,"full_checks_all_45":all45},
 "controls":{"synthetic_five_cell_factorization":"pass","length_129_impossibility":"pass"},
 "interpretation":"This is a deterministic feasibility sample, not an exhaustive C^5 membership decision. Any exact_D2_hits count is a genuine sampled factorization witness; zero hits would not prove non-membership.",
 "limitations":["A full scan tests D2_size*C_size center/prefix pairs per target.",
  "Sampling every 100th lexicographically sorted D2 word does not certify absence of a factorization.",
  "The 45-row source family collapses to three distinct target words; a complete membership decision need only examine these three words, then propagate by exact word identity.",
  "No conclusion about the full normal closure, peripheral preservation, or geometric realization follows."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583ae_five_cell_feasibility.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"status":out["status"],"distinct_targets":3,"full_checks_per_target":per,"full_checks_all_45":all45,"sample_results":rows},indent=2))
