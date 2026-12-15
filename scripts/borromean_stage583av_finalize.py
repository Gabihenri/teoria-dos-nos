import json,re,sys,itertools
from pathlib import Path
lines=Path("stage583av_results.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) prefix_keys=(\d+) postings=(\d+) sample_c=(\d+) sample_p=(\d+) targets=(\d+)",lines[0]);assert m,lines[0]
c,d,keys,posts,nc,np,nt=map(int,m.groups());assert (c,d,nc,np,nt)==(1123,1258837,32,64,3)
rows=Path("stage583ae_targets.txt").read_text().splitlines();targets=[list(map(int,x.split())[4:]) for x in rows[1:]]
def red(a,b):
 z=list(a)
 for x in b:
  if z and z[-1]==-x:z.pop()
  else:z.append(x)
 return z
def inv(w):return [-x for x in reversed(w)]
R=[[2,-3,-2,3,1,-3,2,3,-2,-1],[3,-1,-3,1,2,-1,3,1,-3,-2],[1,-2,-1,2,3,-2,1,2,-1,-3]]
C={()}
for r in R:
 for n in range(4):
  for x in itertools.product((1,-1,2,-2,3,-3),repeat=n):
   if any(x[i]==-x[i-1] for i in range(1,n)):continue
   for b in (r,inv(r)):C.add(tuple(red(red(list(x),b),inv(list(x)))))
pat=re.compile(r"TARGET (\d+) c_samples=(\d+) p_samples_per_c=(\d+) queries=(\d+) candidate_pairs=(\d+) hits=(\d+) seconds=([0-9.eE+-]+)")
out=[]
for i,line in enumerate(lines[1:4]):
 m=pat.fullmatch(line);assert m,line
 t,cs,ps,qs,cand,hits=map(int,m.groups()[:6]);sec=float(m.group(7))
 assert t==i and (cs,ps,qs)==(32,64,2048) and cand>=hits>=0 and sec>0
 witness=None
 if len(lines)>4+i and lines[4+i].startswith("WITNESS "):
  parts=lines[4+i].split();assert parts[0]=="WITNESS";cid=int(parts[1].split("=")[1]);pos=2;cells=[]
  for _ in range(7):
   L=int(parts[pos]);pos+=1;cell=list(map(int,parts[pos:pos+L]));pos+=L;assert len(cell)==L and L<=16 and tuple(cell) in C;cells.append(cell)
  assert pos==len(parts);prod=[]
  for cell in cells:prod=red(prod,cell)
  assert prod==targets[i];witness={"c_id":cid,"cells":cells,"product":prod}
 assert (hits>0)==(witness is not None)
 out.append({"target":t,"c_samples":cs,"p_samples_per_c":ps,"queries":qs,"candidate_pairs":cand,"hits":hits,"elapsed_seconds":sec,"witness":witness})
pos=next((x for x in lines if x.startswith("POSITIVE_CONTROL ")),None);assert pos
m=re.fullmatch(r"POSITIVE_CONTROL target_length=(\d+) c_id=1 r_id=2 q_id=3 recovered=yes",pos);assert m
result={"stage":"583-AV","status":"seven_cell_feasibility_sample","domain":{"C_size":c,"D2_size":d},"results":out,"positive_control":{"target_length":int(m.group(1)),"recovered":True},"limitations":["Only 32 of 1,123 possible first cells c and 64 of 1,258,837 p values per c were sampled.","Zero sample hits do not decide C^7 membership or the full normal closure."]}
Path("certificados").mkdir(exist_ok=True);Path("certificados/borromean_stage583av_c7_sample.json").write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result,indent=2))
