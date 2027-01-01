#!/usr/bin/env python3
"""AH.7.818-C15: cross-model integral Gamma(2) conjugacy of finite matrix pairs."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah817","ah7817_c15_bounded_integral_gamma2_conjugacy.py")
def main():
 BOUND=12
 Xs=[]
 for a,b,c,d in product(range(-BOUND,BOUND+1),repeat=4):
  X=((a,b),(c,d));det=prev.det(X)
  if det in (1,-1) and a%2==1 and b%2==0 and c%2==0 and d%2==1:
   Xs.append(X)
 M2=prev.pairs_for("M2");M3=prev.pairs_for("M3")
 assert len(M2)==len(M3)==16
 edges=[]
 for i,p in enumerate(M2):
  for j,q in enumerate(M3):
   witnesses=[X for X in Xs if prev.conjugate(X,p)==q]
   if witnesses:edges.append((i,j,witnesses[0]))
 deg2={i:sum(a==i for a,_,_ in edges) for i in range(16)}
 deg3={j:sum(b==j for _,b,_ in edges) for j in range(16)}
 print(f"search bound={BOUND}; Gamma(2) conjugators={len(Xs)}")
 print(f"M2-to-M3 explicit cross-model conjugacies={len(edges)}")
 print(f"M2 degree histogram={ {d:list(deg2.values()).count(d) for d in sorted(set(deg2.values()))} }")
 print(f"M3 degree histogram={ {d:list(deg3.values()).count(d) for d in sorted(set(deg3.values()))} }")
 for i,j,X in edges:
  assert prev.det(X) in (1,-1)
  assert X[0][0]%2==1 and X[0][1]%2==0 and X[1][0]%2==0 and X[1][1]%2==1
  assert prev.conjugate(X,M2[i])==M3[j]
 graph={("M2",i):set() for i in range(16)}
 graph.update({("M3",j):set() for j in range(16)})
 for i,j,_ in edges:
  graph[("M2",i)].add(("M3",j));graph[("M3",j)].add(("M2",i))
 unseen=set(graph);components=[]
 while unseen:
  root=min(unseen);comp={root};stack=[root];unseen.remove(root)
  while stack:
   v=stack.pop()
   for w in graph[v]&unseen:unseen.remove(w);comp.add(w);stack.append(w)
  components.append(comp)
 sizes=sorted((sum(v[0]=="M2" for v in comp),sum(v[0]=="M3" for v in comp)) for comp in components)
 print(f"bipartite connected components (M2,M3)={sizes}")
 assert all(a==b and a>0 for a,b in sizes)
 print("PASS: every reported cross-model edge has an explicit unimodular witness X≡I mod 2.")
 print("LIMIT: no edge found in the bounded box is not a proof of no cross-model integral conjugacy.")
if __name__=="__main__":main()
