#!/usr/bin/env python3
"""AH.7.353: explicit global combinatorial maps on both sides of R2."""
def cycles(p):
    unseen=set(p); out=[]
    while unseen:
        s=min(unseen); x=s; c=[]
        while x in unseen:
            unseen.remove(x); c.append(x); x=p[x]
        if x != s: raise ValueError("invalid permutation cycles")
        out.append(tuple(c))
    return tuple(out)

def components(vertices, adjacency):
    unseen=set(vertices); out=[]
    while unseen:
        root=min(unseen); unseen.remove(root); stack=[root]; comp=[]
        while stack:
            v=stack.pop(); comp.append(v)
            for w in adjacency[v]:
                if w in unseen: unseen.remove(w); stack.append(w)
        out.append(tuple(sorted(comp)))
    return tuple(sorted(out))

def before_map():
    return {"edges":[(0,1),(2,3)],"rotations":{0:[0,1],1:[2,3]},
            "crossings":{},"over":{}}

def after_map():
    return {"edges":[(0,2),(1,3),(4,6),(5,7)],
            "rotations":{0:[0,1,4,5],1:[3,2,7,6]},
            "crossings":{0:[(0,4),(1,5)],1:[(3,7),(2,6)]},
            "over":{0:(0,4),1:(2,6)}}

def validate(m):
    edges,rot,cross,over=m["edges"],m["rotations"],m["crossings"],m["over"]
    darts=[d for e in edges for d in e]
    if not darts or len(darts)!=len(set(darts)) or set(darts)!={d for r in rot.values() for d in r}:
        raise ValueError("inconsistent dart set")
    alpha={}
    for a,b in edges:
        if a==b: raise ValueError("fixed dart")
        alpha[a]=b; alpha[b]=a
    sigma={}; dv={}
    for v,r in rot.items():
        if len(r) not in (2,4) or len(set(r))!=len(r): raise ValueError("invalid valence")
        for i,d in enumerate(r):
            if d in dv: raise ValueError("duplicate dart")
            dv[d]=v; sigma[d]=r[(i+1)%len(r)]
    if set(cross)!={v for v,r in rot.items() if len(r)==4} or set(over)!=set(cross):
        raise ValueError("crossing decorations incomplete")
    tau={}
    for v,r in rot.items():
        pairs=[(r[0],r[1])] if len(r)==2 else [tuple(p) for p in cross[v]]
        if len(r)==4:
            if len(pairs)!=2 or set(pairs[0])&set(pairs[1]) or set(pairs[0])|set(pairs[1])!=set(r):
                raise ValueError("crossing pairs do not partition darts")
            pos={d:i for i,d in enumerate(r)}
            if any((pos[a]-pos[b])%4!=2 for a,b in pairs): raise ValueError("crossing branches not opposite")
            if tuple(over[v]) not in pairs and tuple(reversed(over[v])) not in pairs:
                raise ValueError("invalid over-strand")
        for a,b in pairs: tau[a]=b; tau[b]=a
    adj={v:set() for v in rot}
    for a,b in edges:
        x,y=dv[a],dv[b]; adj[x].add(y); adj[y].add(x)
    graph=components(rot,adj)
    faces=cycles({d:sigma[alpha[d]] for d in darts})
    euler=len(rot)-len(edges)+len(faces)
    if euler!=2*len(graph): raise ValueError("planar Euler relation V-E+F=2C fails")
    sadj={d:{alpha[d],tau[d]} for d in darts}
    strands=components(darts,sadj)
    return {"V":len(rot),"E":len(edges),"F_boundary_cycles":len(faces),
            "projection_components":len(graph),"strand_components":len(strands),
            "euler":euler,"2C":2*len(graph)}

def verify():
    a,b=validate(before_map()),validate(after_map())
    assert a["strand_components"]==b["strand_components"]==2
    assert a["F_boundary_cycles"]==b["F_boundary_cycles"]==4
    assert a["projection_components"]==2 and b["projection_components"]==1
    assert a["euler"]==a["2C"]==4 and b["euler"]==b["2C"]==2
    assert len(before_map()["crossings"])==0 and len(after_map()["crossings"])==2
    return {"before":a,"after":b,"preserved":["two closed strands","four face-boundary cycles"],
            "scope":"Two explicit global fixtures; no general automatic patch substitution."}
if __name__=="__main__": print(verify())
