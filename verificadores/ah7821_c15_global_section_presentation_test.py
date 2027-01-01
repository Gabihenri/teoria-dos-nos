#!/usr/bin/env python3
"""AH.7.821-C15: test global sections by lifting finite presentation generators."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
sec=load("ah759","ah7759_c15_pairwise_section_equations.py")
ah=sec.ah.ah
V=ah.VEC; Z=sec.ah.Z
ID3=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
ID2=tuple(tuple(int(i==j) for j in range(2)) for i in range(2))
ID4=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
def gp_mul(x,y):return mm(x[0],y[0]),mm(x[1],y[1])
def gp_pow(x,n):
 z=(ID3,ID2)
 for _ in range(n):z=gp_mul(z,x)
 return z
def gp_order(x):
 for n in range(1,25):
  if gp_pow(x,n)==(ID3,ID2):return n
 raise AssertionError
def gp_closure(gens):
 seen={(ID3,ID2)};todo=list(seen)
 while todo:
  x=todo.pop()
  for g in gens:
   y=gp_mul(x,g)
   if y not in seen:seen.add(y);todo.append(y)
 return seen
def lift_id(x):
 A,C,h=x
 return A==ID3 and all(C(z)==z for z in Z) and all(h(u)==(0,0,0,0) for u in V)
def lift_mul(x,y):return sec.compose_data(x,y)
def lift_pow(x,n):
 z=(ID3,lambda z:z,lambda u:(0,0,0,0))
 for _ in range(n):z=lift_mul(z,x)
 return z
def lift_inv(x):
 A,C,h=x
 # Find inverse among candidates with projected inverse; finite group candidate set.
 raise NotImplementedError
def same(x,y):return sec.same_lift(x,y)
def find_generators(G):
 if len(G)==8:
  for r,s in product(G,repeat=2):
   if gp_order(r)==4 and gp_order(s)==2 and gp_mul(gp_mul(s,r),s)==gp_pow(r,3) and len(gp_closure([r,s]))==8:
    return "D8",r,s
 else:
  for s,t in product(G,repeat=2):
   if gp_order(s)==2 and gp_order(t)==3 and gp_order(gp_mul(s,t))==4 and len(gp_closure([s,t]))==24:
    return "S4",s,t
 raise AssertionError("presentation generators not found")
def main():
 for name in ("M2","M3"):
  for k in (1,2,3):
   q=ah.split_data(name,k);G=set(ah.liftable(name,k))
   kind,g1,g2=find_generators(G)
   C1=sec.candidates(q,*g1);C2=sec.candidates(q,*g2)
   # A homomorphic section exists iff some generator lifts satisfy
   # the defining presentation relations; the projections generate G.
   solutions=[]
   for x,y in product(C1,C2):
    if kind=="D8":
     ok=(lift_id(lift_pow(x,4)) and lift_id(lift_pow(y,2))
         and same(lift_mul(lift_mul(y,x),y),lift_pow(x,3)))
    else:
     ok=(lift_id(lift_pow(x,2)) and lift_id(lift_pow(y,3))
         and lift_id(lift_pow(lift_mul(x,y),4)))
    if ok:solutions.append((x,y))
   print(f"{name}, k={k}: quotient={kind}; generator fibers=({len(C1)},{len(C2)}); relation-satisfying lift pairs={len(solutions)}")
   if solutions:
    print("  PASS: a homomorphic section exists for this finite quotient.")
   else:
    print("  NO PRESENTATION-LIFT PAIR: no section exists in this finite model.")
 print("LIMIT: finite quotient sections do not establish splitting of the integral Aut(N_v) extension.")
if __name__=="__main__":main()
