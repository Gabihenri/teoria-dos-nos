#!/usr/bin/env python3
"""AH.7.756-C15 — presentations of the finite liftable quotient G."""
import importlib.util
from pathlib import Path
from itertools import product

spec=importlib.util.spec_from_file_location(
    "ah751",Path(__file__).with_name("ah7751_c15_liftable_pairing_isometries.py"))
ah=importlib.util.module_from_spec(spec); spec.loader.exec_module(ah)

ID=(ah.ident(3),ah.ident(2)) if hasattr(ah,"ident") else (
 tuple(tuple(int(i==j) for j in range(3)) for i in range(3)),
 tuple(tuple(int(i==j) for j in range(2)) for i in range(2)))
def mm(A,B):
    return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
def mul(x,y):
    return mm(x[0],y[0]),mm(x[1],y[1])
def power(x,n):
    z=ID
    for _ in range(n): z=mul(z,x)
    return z
def order(x):
    for n in range(1,25):
        if power(x,n)==ID:return n
    raise AssertionError("order bound exceeded")
def closure(gens):
    seen={ID}; todo=[ID]
    while todo:
        x=todo.pop()
        for g in gens:
            y=mul(x,g)
            if y not in seen: seen.add(y);todo.append(y)
    return seen
def main():
    for name in ah.MODELS:
      for k in range(1,9):
        G=set(ah.liftable(name,k))
        if len(G)==24:
          found=None
          for s,t in product(G,repeat=2):
            if order(s)==2 and order(t)==3 and order(mul(s,t))==4:
              if len(closure([s,t]))==24:
                found=(s,t);break
          assert found is not None,(name,k,"S4 generators")
          s,t=found
          assert power(s,2)==ID and power(t,3)==ID and power(mul(s,t),4)==ID
          print(f"{name}, k={k}: G=S4; generators orders (2,3), product order 4; closure 24")
        else:
          assert len(G)==8
          found=None
          for r,s in product(G,repeat=2):
            if order(r)==4 and order(s)==2 and mul(mul(s,r),s)==power(r,3):
              if len(closure([r,s]))==8:
                found=(r,s);break
          assert found is not None,(name,k,"D8 generators")
          r,s=found
          assert power(r,4)==ID and power(s,2)==ID
          assert mul(mul(s,r),s)==power(r,3)
          print(f"{name}, k={k}: G=D8; r order 4, s order 2, srs=r^-1; closure 8")
    print("PASS: explicit finite presentations verified by generator relations and closure.")
    print("These are presentations of G only; they do not establish a section into Aut(N_v).")
if __name__=="__main__":main()
