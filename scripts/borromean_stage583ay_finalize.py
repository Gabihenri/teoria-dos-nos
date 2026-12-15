import json,re,sys,itertools
from pathlib import Path
target,shard=map(int,sys.argv[1:3])
lines=Path("stage583ay_output.txt").read_text().splitlines()
m=re.fullmatch(r"META C=(\d+) D2=(\d+) prefix_keys=(\d+) postings=(\d+) c_per_p=(\d+)",lines[0]);assert m,lines[0]
c,d,keys,posts,cp=map(int,m.groups());assert (c,d,cp)==(1123,1258837,1123) and keys>0 and posts>0
m=re.fullmatch(r"RESULT target=(\d+) shard=(\d+) shards=(\d+) start=(\d+) end=(\d+) p_count=(\d+) c_queries=(\d+) candidate_pairs=(\d+) hits=(\d+) seconds=([0-9.eE+-]+)",lines[1]);assert m,lines[1]
t,s,S,start,end,count,cq,candidates,hits=map(int,m.groups()[:9]);sec=float(m.group(10))
N=1258837;es=N*s//16;ee=N*(s+1)//16
assert (t,s,S,start,end,count,cq)==(target,shard,16,es,ee,ee-es,(ee-es)*1123)
assert candidates>=hits>=0 and sec>0
rows=Path("stage583ae_targets.txt").read_text().splitlines();targets=[list(map(int,x.split()))[4:] for x in rows[1:]]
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
assert len(C)==1123
witness=None
if len(lines)>2:
 parts=lines[2].split();assert parts[0]=="WITNESS";cid=int(parts[1].split("=")[1]);pos=2;cells=[]
 for _ in range(7):
  L=int(parts[pos]);pos+=1;cell=list(map(int,parts[pos:pos+L]));pos+=L;assert len(cell)==L and L<=16 and tuple(cell) in C;cells.append(cell)
 assert pos==len(parts);product=[]
 for cell in cells:product=red(product,cell)
 assert product==targets[target];witness={"c_id":cid,"cells":cells,"product":product}
assert (hits>0)==(witness is not None)
out={"stage":"583-AY","target":t,"shard":s,"shards":S,"start":start,"end":end,"p_count":count,"c_queries":cq,"candidate_pairs":candidates,"hits":hits,"elapsed_seconds":sec,"witness":witness,"index":{"prefix_keys":keys,"postings":posts}}
Path("certificados").mkdir(exist_ok=True);Path("certificados/stage583ay_shard.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out))
