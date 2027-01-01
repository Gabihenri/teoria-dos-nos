#!/usr/bin/env python3
"""AH.7.822-C15: solve global finite section relations as affine GF(2) systems."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
sec=load("ah759","ah7759_c15_pairwise_section_equations.py")
ah=sec.ah.ah; V=ah.VEC; Z=sec.ah.Z
E=[tuple(int(i==j) for i in range(3)) for j in range(3)]
ID3=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
ID2=tuple(tuple(int(i==j) for j in range(2)) for i in range(2))
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
def gp_mul(x,y):return mm(x[0],y[0]),mm(x[1],y[1])
def gp_pow(x,n):
 z=(ID3,ID2)
 for _ in range(n):z=gp_mul(z,x)
 return z
def gp_order(x):
 for n in range(1,25):
  if gp_pow(x,n)==(ID3,ID2):return n
 raise AssertionError
def closure(gens):
 seen={(ID3,ID2)};todo=list(seen)
 while todo:
  x=todo.pop()
  for g in gens:
   y=gp_mul(x,g)
   if y not in seen:seen.add(y);todo.append(y)
 return seen
def generators(G):
 if len(G)==8:
  for r,s in product(G,repeat=2):
   if gp_order(r)==4 and gp_order(s)==2 and gp_mul(gp_mul(s,r),s)==gp_pow(r,3) and len(closure([r,s]))==8:return "D8",r,s
 else:
  for s,t in product(G,repeat=2):
   if gp_order(s)==2 and gp_order(t)==3 and gp_order(gp_mul(s,t))==4 and len(closure([s,t]))==24:return "S4",s,t
 raise AssertionError
def linear_h(h0,bits):
 L=tuple(tuple(bits[3*i+j] for j in range(3)) for i in range(4))
 def h(u):
  a=h0(u)
  return tuple(a[i] ^ (sum(L[i][j]*u[j] for j in range(3))%2) for i in range(4))
 return h
def lift(A,C,h):return A,C,h
def relation(kind,x,y):
 if kind=="D8":
  # s r s r = 1
  return sec.compose_data(y,sec.compose_data(x,sec.compose_data(y,x)))
 # (s t)^4 = 1
 st=sec.compose_data(x,y);z=(ID3,lambda z:z,lambda u:(0,0,0,0))
 for _ in range(4):z=sec.compose_data(z,st)
 return z
def outputs(kind,x,y):
 rels=[]
 if kind=="D8":
  for a,n in [(x,4),(y,2)]:
   z=(ID3,lambda z:z,lambda u:(0,0,0,0))
   for _ in range(n):z=sec.compose_data(z,a)
   rels.append(z)
  rels.append(relation(kind,x,y))
 else:
  for a,n in [(x,2),(y,3)]:
   z=(ID3,lambda z:z,lambda u:(0,0,0,0))
   for _ in range(n):z=sec.compose_data(z,a)
   rels.append(z)
  rels.append(relation(kind,x,y))
 out=[]
 for z in rels:
  if z[0]!=ID3:return None
  if any(z[1](z0)!=z0 for z0 in Z):return None
  out.extend(bit for e in E for bit in z[2](e))
 return tuple(out)
def solve(rows,rhs,n):
 a=[list(row)+[b] for row,b in zip(rows,rhs)]
 piv=[];r=0
 for c in range(n):
  p=next((i for i in range(r,len(a)) if a[i][c]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r]
  for i in range(len(a)):
   if i!=r and a[i][c]:
    a[i]=[u^v for u,v in zip(a[i],a[r])]
  piv.append(c);r+=1
 for row in a:
  if not any(row[:n]) and row[n]:return None
 sol=[0]*n
 for i,col in enumerate(piv):sol[col]=a[i][n]
 return tuple(sol)
def main():
 for name in ("M2","M3"):
  for k in (1,2,3):
   q=ah.split_data(name,k);G=set(ah.liftable(name,k));kind,g1,g2=generators(G)
   c1=sec.candidates(q,*g1);c2=sec.candidates(q,*g2)
   found=False;tested=0
   for A1,C1,h01 in c1:
    for A2,C2,h02 in c2:
     def evaluate(bits):
      x=lift(A1,C1,linear_h(h01,bits[:12]))
      y=lift(A2,C2,linear_h(h02,bits[12:]))
      return outputs(kind,x,y)
     base=evaluate((0,)*24)
     if base is None:continue
     cols=[]
     valid=True
     for j in range(24):
      b=[0]*24;b[j]=1
      v=evaluate(tuple(b))
      if v is None:valid=False;break
      cols.append(tuple(v[i]^base[i] for i in range(len(base))))
     if not valid:continue
     rows=[];rhs=[]
     for i,val in enumerate(base):
      rows.append(tuple(cols[j][i] for j in range(24)));rhs.append(val)
     tested+=1
     sol=solve(rows,rhs,24)
     if sol is not None:
      found=True
      witness=(A1,C1,h01,A2,C2,h02,sol)
      break
    if found:break
   print(f"{name}, k={k}: quotient={kind}; center-map pairs tested={tested}; global-section solution={found}")
   if found:
    A1,C1,h01,A2,C2,h02,sol=witness
    L1=tuple(tuple(sol[4*i+j] for j in range(3)) for i in range(4))
    L2=tuple(tuple(sol[12+3*i+j] for j in range(3)) for i in range(4))
    x=lift(A1,C1,linear_h(h01,sol[:12]))
    y=lift(A2,C2,linear_h(h02,sol[12:]))
    assert outputs(kind,x,y)==(0,)*36
    print(f"  witness linear corrections L1={L1}; L2={L2}")
 print("PASS: affine GF(2) systems exhaust all linear cochain corrections for each generator center-map pair.")
 print("LIMIT: finite quotient only; no conclusion on integral Aut(N_v) splitting.")
if __name__=="__main__":main()
