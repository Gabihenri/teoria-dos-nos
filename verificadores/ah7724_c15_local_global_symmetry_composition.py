#!/usr/bin/env python3
"""AH.7.724-C15: composition of local maximizer symmetry and global involution."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
G={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def connected(chosen):
    adj={v:set() for v in V}
    for e in chosen:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    return len(seen)==6

def load_edge(tree,removed):
    adj={v:set() for v in V}
    for e in tree:
        if e==removed: continue
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); sizes=[]
    for root in V:
        if root in seen: continue
        stack=[root]; seen.add(root); n=0
        while stack:
            u=stack.pop(); n+=1
            for w in adj[u]-seen:
                seen.add(w); stack.append(w)
        sizes.append(n)
    return sum(sizes[i]*sizes[j] for i in range(len(sizes)) for j in range(i+1,len(sizes)))

def load_vertex(tree,removed):
    adj={v:set() for v in V if v!=removed}
    for e in tree:
        u,v=tuple(e)
        if removed not in e:
            adj[u].add(v); adj[v].add(u)
    seen=set(); sizes=[]
    for root in adj:
        if root in seen: continue
        stack=[root]; seen.add(root); n=0
        while stack:
            u=stack.pop(); n+=1
            for w in adj[u]-seen:
                seen.add(w); stack.append(w)
        sizes.append(n)
    return sum(sizes[i]*sizes[j] for i in range(len(sizes)) for j in range(i+1,len(sizes)))

def image_tree(tree,p):
    return frozenset(frozenset(p[x] for x in e) for e in tree)

def local_permutation(tree):
    el={e:load_edge(tree,e) for e in tree}
    vl={v:load_vertex(tree,v) for v in V}
    me=max(el.values()); mv=max(vl.values())
    edges=frozenset(e for e,x in el.items() if x==me)
    marked=frozenset(v for v,x in vl.items() if x==mv)
    support=frozenset(x for e in edges for x in e)
    deg={v:sum(v in e for e in edges) for v in support}
    if len(edges)==1:
        u,v=tuple(next(iter(edges)))
        local={x:x for x in V}; local[u]=v; local[v]=u
    else:
        assert len(edges)==2 and len(support)==3
        center=next(v for v in support if deg[v]==2)
        leaves=sorted(support-{center})
        local={x:x for x in V}; local[leaves[0]]=leaves[1]; local[leaves[1]]=leaves[0]
    return edges,marked,support,local,me,mv

trees=[frozenset(c) for c in itertools.combinations(E,5) if connected(c)]
assert len(trees)==15
classes=Counter()
fixed_global=0
local_equals_global=0
global_preserves_local_subgraph=0
composition_orders=Counter()
records=[]
for tree in trees:
    edges,marked,support,L,me,mv=local_permutation(tree)
    image=image_tree(tree,G)
    global_fixed=(image==tree)
    fixed_global+=global_fixed
    support_invariant={G[x] for x in support}==set(support)
    if support_invariant:
        global_preserves_local_subgraph+=1
        equal=all(L[x]==G[x] for x in support)
    else:
        equal=False
    local_equals_global+=equal
    # Composition L o G is computed on support when G preserves it; otherwise on union closure.
    domain=set(support)
    domain.update(G[x] for x in support)
    domain.update(L[x] for x in support)
    def compose(x): return L[G[x]]
    # The maps are permutations on V; compute order of their composition.
    p={x:compose(x) for x in V}
    cur={x:x for x in V}; order=0
    while True:
        order+=1
        cur={x:p[cur[x]] for x in V}
        if all(cur[x]==x for x in V): break
        assert order<13
    composition_orders[order]+=1
    status=("global-fixed" if global_fixed else "global-paired",
            "support-invariant" if support_invariant else "support-moved",
            "same-on-support" if equal else "distinct-or-not-comparable",
            len(edges),me,mv)
    classes[status]+=1
    records.append((tree,status,edges,marked,support,L,global_fixed,support_invariant,equal,order))
    # Global action maps maximizer data equivariantly.
    target=local_permutation(image)
    assert target[0]==frozenset(frozenset(G[x] for x in e) for e in edges)
    assert target[1]==frozenset(G[x] for x in marked)

assert sum(classes.values())==15
print("spanning_trees",len(trees))
print("global_involution_fixed_trees",fixed_global)
print("global_involution_preserves_local_support",global_preserves_local_subgraph)
print("local_equals_global_on_support",local_equals_global)
print("composition_order_distribution",sorted(composition_orders.items()))
print("joint_classes")
for sig,n in sorted(classes.items()): print(sig,n)
print("tree_records")
for i,r in enumerate(records,1):
    tree,status,edges,marked,support,L,gf,si,eq,order=r
    print(i,status,"support",sorted(support),"local_swap",[(x,L[x]) for x in sorted(support) if L[x]!=x],"composition_order",order)
print("AH.724 PASS: local/global symmetry composition verified on all 15 trees.")
print("Scope: finite quotient spanning-tree automorphisms only; no topological conclusion.")
