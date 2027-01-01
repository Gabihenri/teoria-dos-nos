#!/usr/bin/env python3
"""AH.7.806-C15: test whether AH.805 fiber maps come from Hom(V,T) actions."""
import importlib.util
from pathlib import Path
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah805=load("ah805","ah7805_c15_affine_coordinate_equivalence.py")
ah7751=load("ah7751","ah7751_c15_liftable_pairing_isometries.py")
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
Z6=(0,)*6
def span(basis):
 out={Z6}
 for v in basis:out|={xor(x,v) for x in list(out)}
 return out
def basis_of(S):
 b=[];W={Z6}
 for v in sorted(S):
  if v not in W:b.append(v);W=span(b)
 return b
def split(v):return v[:6],v[6:]
def kernel(V,side):
 return {x if side==0 else y for x,y in (split(v) for v in V) if (y==Z6 if side==0 else x==Z6)}
def choose(V,Kr,Ks):
 br=basis_of(Kr);bs=basis_of(Ks);wr=span(br);ws=span(bs);pairs=[]
 for v in sorted(V):
  x,y=split(v)
  if x not in wr and y not in ws:
   pairs.append((x,y));wr=span(br+[p[0] for p in pairs]);ws=span(bs+[p[1] for p in pairs])
   if len(pairs)==3:break
 assert len(pairs)==3 and len(wr)==len(ws)==64
 return br,bs,pairs
def linmap(src,dst,x):
 for mask in range(64):
  v=Z6
  for i in range(6):
   if mask>>i&1:v=xor(v,src[i])
  if v==x:
   out=Z6
   for i in range(6):
    if mask>>i&1:out=xor(out,dst[i])
   return out
 raise AssertionError("basis solve failed")
def encode(M):return tuple(M[i][j] for i in range(2) for j in range(3))
def action(A,B,x):
 M=(x[:3],x[3:])
 # B M A^{-1}, with A acting on V (3x3), B on T (2x2).
 Ai=ah7751.inv(A)
 BM=tuple(tuple(sum(B[i][r]*M[r][j] for r in range(2))%2 for j in range(3)) for i in range(2))
 out=tuple(tuple(sum(BM[i][r]*Ai[r][j] for r in range(3))%2 for j in range(3)) for i in range(2))
 return encode(out)
def lin_apply(cols,x):
 out=Z6
 for i in range(6):
  if x[i]:out=xor(out,cols[i])
 return out
def main():
 A2=ah805.ah803.solution_set("M2");A3=ah805.ah803.solution_set("M3")
 o2=min(A2);o3=min(A3);V2={xor(v,o2) for v in A2};V3={xor(v,o3) for v in A3}
 k2r=kernel(V2,0);k2s=kernel(V2,1);k3r=kernel(V3,0);k3s=kernel(V3,1)
 r2,s2,p2=choose(V2,k2r,k2s);r3,s3,p3=choose(V3,k3r,k3s)
 sr2=r2+[p[0] for p in p2];ss2=s2+[p[1] for p in p2]
 sr3=r3+[p[0] for p in p3];ss3=s3+[p[1] for p in p3]
 F=lambda x:linmap(sr2,sr3,x);G=lambda x:linmap(ss2,ss3,x)
 # The 24 pairing isometries induce the admissible Hom(V,T) action.
 actions={tuple(action(A,B,tuple(int(i==j) for i in range(6))) for j in range(6)) for A,B in ah7751.ISO}
 # Represent each linear map by its six columns; compare all 64 vectors.
 fcols=tuple(F(tuple(int(i==j) for i in range(6))) for j in range(6))
 gcols=tuple(G(tuple(int(i==j) for i in range(6))) for j in range(6))
 admissible=[(A,B) for A,B in ah7751.ISO if
   tuple(action(A,B,tuple(int(i==j) for i in range(6))) for j in range(6))==fcols]
 admissible_g=[(A,B) for A,B in ah7751.ISO if
   tuple(action(A,B,tuple(int(i==j) for i in range(6))) for j in range(6))==gcols]
 print(f"pairing-isometry action image size={len(actions)} on Hom(V,T).")
 print(f"AH.805 first map F in admissible image: {bool(admissible)}.")
 print(f"AH.805 second map G in admissible image: {bool(admissible_g)}.")
 if admissible: print(f"F witnesses (A,B)={admissible[0]}")
 if admissible_g: print(f"G witnesses (A,B)={admissible_g[0]}")
 assert len(actions)==24
 # Do not assert membership: the exact negative/positive result is the finding.
 # Stronger test: allow independent admissible actions on the r and s
 # twist factors, and the unique affine translation forced by origins.
 all_maps=[]
 for A,B in ah7751.ISO:
  cols=tuple(action(A,B,tuple(int(i==j) for i in range(6))) for j in range(6))
  all_maps.append((A,B,cols))
 admissible_pairs=[]
 for ar,br,fr in all_maps:
  for ass,bs,gs in all_maps:
   mapped={(lin_apply(fr,x),lin_apply(gs,y)) for x,y in map(lambda v:(v[:6],v[6:]),V2)}
   if mapped!={ (v[:6],v[6:]) for v in V3}:continue
   dr=xor(o3[:6],lin_apply(fr,o2[:6]))
   ds=xor(o3[6:],lin_apply(gs,o2[6:]))
   translated={(xor(lin_apply(fr,x),dr),xor(lin_apply(gs,y),ds))
               for x,y in map(lambda v:(v[:6],v[6:]),A2)}
   if translated=={(v[:6],v[6:]) for v in A3}:
    admissible_pairs.append(((ar,br),(ass,bs)))
 print(f"independent admissible action pairs mapping the full affine fibers: {len(admissible_pairs)}.")
 if admissible_pairs: print(f"first admissible pair: {admissible_pairs[0]}")
 print("PASS: exact comparison against all 24 actions independently on each factor (576 pairs).")
 print("LIMIT: tests the finite pairing-isometry image; does not include unclassified full Aut(N) actions.")
 print("No group or topological equivalence is inferred.")
if __name__=="__main__":main()
