#!/usr/bin/env python3
"""AH.7.518: explicit mod-2 Bockstein obstruction on affine presentation relators."""
MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0),
       "chars":((0,0,0,0,1),(0,1,0,1,0),(1,0,0,0,0),(0,1,0,0,0))},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0),
       "chars":((1,0,0,0,0),(0,0,0,0,1),(0,0,0,1,0))},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0),
       "chars":((1,0,0,1,0),(1,0,0,1,1),(0,0,0,1,0))},
}
def dot(x,v):return sum(a*b for a,b in zip(x,v))
def main():
 for name,d in MODELS.items():
  H,a,chars=d["H"],d["a"],d["chars"]
  rows=[]
  for c in chars:
   mu,e=c[:4],c[4]
   comm=[]
   conj=[]
   for j in range(4):
    ej=tuple(1 if k==j else 0 for k in range(4))
    Hej=tuple(sum(H[i][k]*ej[k] for k in range(4)) for i in range(4))
    delta=dot(mu,ej)-dot(mu,Hej)
    assert delta%2==0
    conj.append((delta//2)%2)
   square=2*e-dot(mu,a)
   assert square%2==0
   row=tuple(conj)+((square//2)%2,)
   rows.append(row)
  assert len(rows)==len(chars)
  print(name,": rows = characters, columns = conjugation relators 1..4 and square relator")
  for row in rows:print(" ",row)
  print(name,": rank of relator-obstruction matrix =",rank2(rows))
 print("PASS: integral lifts of the mod-2 characters give exact relator Bockstein obstructions.")
 print("Scope: presentation 2-skeleton cochains; no identification with a chosen H2 basis is asserted.")
def rank2(rows):
 a=[list(r) for r in rows]; rank=0
 for col in range(len(a[0])):
  p=next((i for i in range(rank,len(a)) if a[i][col]),None)
  if p is None:continue
  a[rank],a[p]=a[p],a[rank]
  for i in range(len(a)):
   if i!=rank and a[i][col]:a[i]=[x^y for x,y in zip(a[i],a[rank])]
  rank+=1
  if rank==len(a):break
 return rank
if __name__=="__main__":main()
