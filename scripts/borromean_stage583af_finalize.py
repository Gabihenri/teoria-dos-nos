import hashlib,json,re
from pathlib import Path
manifest=json.loads(Path("stage583ae_target_manifest.json").read_text())
targets_path=Path("stage583ae_targets.txt")
assert hashlib.sha256(targets_path.read_bytes()).hexdigest()==manifest["targets_sha256"]
rows=[]
for line in targets_path.read_text().splitlines()[1:]:
 p=list(map(int,line.split()));rows.append({"pattern_index":p[0],"candidate_index_in_stage582":p[1],"missing_relator_index":p[2],"target_word":p[4:]})
def red(a,b):
 z=list(a)
 for x in b:
  if z and z[-1]==-x:z.pop()
  else:z.append(x)
 return z
def inv(w):return [-x for x in reversed(w)]
def conjugators(radius):
 out=[[]]
 for n in range(1,radius+1):
  import itertools
  for w in itertools.product((1,-1,2,-2,3,-3),repeat=n):
   if all(w[i]!=-w[i-1] for i in range(1,n)):out.append(list(w))
 return out
R=[[2,-3,-2,3,1,-3,2,3,-2,-1],[3,-1,-3,1,2,-1,3,1,-3,-2],[1,-2,-1,2,3,-2,1,2,-1,-3]]
C=[[]];seen={()}
for r in R:
 for c in conjugators(3):
  for b in (r,inv(r)):
   w=red(red(c,b),inv(c));t=tuple(w)
   if t not in seen:seen.add(t);C.append(w)
assert len(C)==1123
lines=Path("stage583af_cpp_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) max_cell_length=(\d+) max_D2_length=(\d+) targets=(\d+)",lines[0]);assert m,lines[0]
cs,d2,ml,md,n=map(int,m.groups());assert (cs,d2,ml,md,n)==(1123,1258837,16,32,3)
assert lines[1]=="CONTROL positive_five_cell=PASS negative_length_129=PASS fast_complement_crosscheck=PASS"
pat=re.compile(r"TARGET (\d+) pattern=(\d+) candidate=(\d+) missing_relator=(\d+) result=([01]) checks=(\d+) seconds=([0-9.eE+-]+)(.*)")
results=[]
for line in [x for x in lines if x.startswith("TARGET ")]:
 m=pat.fullmatch(line);assert m,line
 order,k,idx,missing,yes,checks,sec=map(int,m.groups()[:6]);sec=float(m.group(7));tail=m.group(8).split()
 assert order==len(results)<3
 src=rows[order];assert (k,idx,missing)==(src["pattern_index"],src["candidate_index_in_stage582"],src["missing_relator_index"])
 found=bool(yes);assert checks<=d2*cs and sec>0
 row={"order":order,"pattern_index":k,"candidate_index_in_stage582":idx,"missing_relator_index":missing,
  "target_word":src["target_word"],"found_in_C5":found,"pair_center_checks":checks,"elapsed_seconds":sec}
 if found:
  pos=0;ws=[]
  for _ in range(5):
   L=int(tail[pos]);pos+=1;w=list(map(int,tail[pos:pos+L]));pos+=L
   assert len(w)==L and all(len(w)<=16 for w in [w]);assert tuple(w) in seen;ws.append(w)
  assert pos==len(tail)
  z=[]
  for w in ws:z=red(z,w)
  assert z==src["target_word"]
  row["witness_cells"]=ws
 else:
  assert not tail and checks==d2*cs
 results.append(row)
assert len(results)==3
w=re.fullmatch(r"WORK full_checks_per_target=(\d+) full_checks_all_targets=(\d+)",lines[-1]);assert w,lines[-1]
per,alln=map(int,w.groups());assert per==d2*cs and alln==per*3
out={"stage":"583-AF","status":"completed_exact_bounded_search",
 "domain":{"C_size":cs,"D2_size":d2,"D2_raw_pairs":1123**2,"max_cell_length":ml,"max_D2_word_length":md,
  "factorization":"w=p*c*q with p,q in D2 and c in C; at most five radius-three relator cells"},
 "method":"Enumerate every p in lexicographically sorted D2 and every c in C; compute q=red((p*c)^-1*w); exact membership lookup q in D2. A negative result is accepted only after all D2_size*C_size pairs are examined.",
 "target_reduction":{"original_rows":45,"distinct_words":3,"source_artifact_id":manifest["source_artifact_id"],"targets_sha256":manifest["targets_sha256"]},
 "summary":{"distinct_targets_tested":3,"positive_C5_fillings":sum(x["found_in_C5"] for x in results),
  "negative_C5_searches":sum(not x["found_in_C5"] for x in results),"full_normal_closure_membership_decided":False},
 "work":{"full_checks_per_target":per,"full_checks_all_distinct_targets":alln,"elapsed_seconds":sum(x["elapsed_seconds"] for x in results)},
 "candidate_results":results,
 "limitations":["This decides membership only in C^5 with conjugator radius at most 3.",
  "A negative result does not establish non-membership in the full normal closure; six or more cells or larger conjugators may be required.",
  "No conclusion about peripheral preservation, geometric realization, or homeomorphism follows."]}
Path("certificados").mkdir(exist_ok=True)
Path("certificados/borromean_stage583af_five_cell_exact_search.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"summary":out["summary"],"work":out["work"],"results":[{k:v for k,v in x.items() if k not in ("target_word","witness_cells")} for x in results]},indent=2))
