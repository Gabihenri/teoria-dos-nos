#!/usr/bin/env python3
"""AH.7.879: marked graph-isomorphism test preserving strand and endpoint labels."""
from pathlib import Path
from fractions import Fraction as Q
import re, xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
SVG=ROOT/"diagramas"/"reidemeister-III.svg"
NAMES=("A","B","C")
PAIRS=(("A","B"),("A","C"),("B","C"))

def parse(root,panel,name):
    node=root.find(f".//*[@id='riii-{panel}-{name}']")
    assert node is not None
    tok=re.findall(r"[ML]|-?\d+(?:\.\d+)?",node.attrib["d"])
    pts=[];i=0
    while i<len(tok):
        assert tok[i] in ("M","L")
        x,y=Q(tok[i+1]),Q(tok[i+2])
        if panel=="after": x-=800
        pts.append((x,y));i+=3
    assert len(pts)>=2 and len(set(pts))>=2
    return tuple(pts)

def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def intersection(a,b,c,d):
    r=sub(b,a);s=sub(d,c);den=cross(r,s)
    if den==0: return None
    z=sub(c,a);t=Q(cross(z,s),den);u=Q(cross(z,r),den)
    if 0<=t<=1 and 0<=u<=1:
        p=(a[0]+t*r[0],a[1]+t*r[1])
        return p,t,u
    return None

def crossing_data(paths):
    result={}
    for a,b in PAIRS:
        hits={}
        for i,(p,q) in enumerate(zip(paths[a],paths[a][1:])):
            for j,(r,s) in enumerate(zip(paths[b],paths[b][1:])):
                hit=intersection(p,q,r,s)
                if hit is None: continue
                point,t,u=hit
                hits.setdefault(point,[]).append((i,t,j,u))
        assert len(hits)==1,(a+b,hits)
        result[a+b]=next(iter(hits))
    return result

def strand_word(name,path,crossings):
    entries=[(Q(0),"L_"+name),(Q(len(path)-1),"R_"+name)]
    for pair,point in crossings.items():
        if name not in pair: continue
        candidates=[]
        for i,(p,q) in enumerate(zip(path,path[1:])):
            hit=intersection(p,q,p,q)
            # Parameter of the already certified crossing point on this segment.
            d=sub(q,p)
            if d[0]!=0: t=Q(point[0]-p[0],d[0])
            elif d[1]!=0: t=Q(point[1]-p[1],d[1])
            else: continue
            if 0<=t<=1 and (p[0]+t*d[0],p[1]+t*d[1])==point:
                candidates.append(Q(i)+t)
        assert candidates,(name,pair,point,"crossing not on strand")
        entries.append((min(candidates),pair))
    entries.sort(key=lambda x:x[0])
    assert entries[0][1]=="L_"+name and entries[-1][1]=="R_"+name
    return tuple(label for _,label in entries),tuple(entries)

def main():
    root=ET.parse(SVG).getroot()
    panels={}
    for panel in ("before","after"):
        paths={n:parse(root,panel,n) for n in NAMES}
        crossings=crossing_data(paths)
        words={n:strand_word(n,paths[n],crossings)[0] for n in NAMES}
        edges=set()
        for n,word in words.items():
            for x,y in zip(word,word[1:]):
                edges.add((n,x,y))
        panels[panel]=(words,edges,crossings)
        print("PANEL",panel)
        for n in NAMES: print("STRAND_ORDER",n,"<".join(words[n]))
        print("MARKED_EDGES",sorted(edges))
        print("CROSSING_POINTS",crossings)
    before,after=panels["before"],panels["after"]
    same_words=all(before[0][n]==after[0][n] for n in NAMES)
    same_edges=before[1]==after[1]
    same_crossing_labels=set(before[2])==set(after[2])=={"AB","AC","BC"}
    assert same_crossing_labels
    print("SAME_CROSSING_LABEL_SET",same_crossing_labels)
    print("SAME_ORDER_ON_EACH_ORIENTED_STRAND",same_words)
    print("SAME_MARKED_EDGE_INCIDENCE",same_edges)
    if same_words and same_edges:
        print("AH.7.879 POSITIVE: label-preserving marked graph isomorphism exists.")
    else:
        print("AH.7.879 NEGATIVE CERTIFICATE: no graph isomorphism can preserve")
        print("all endpoint labels, strand labels A/B/C, crossing-pair labels,")
        print("and the oriented order from L to R on every strand.")
        print("The obstruction is the changed adjacency/order along the strands.")
        print("This is expected for a Reidemeister III move in projection and")
        print("does not obstruct a 3D ambient isotopy.")
    print("No claim of a PL disk map or boundary-relative isotopy is made.")

if __name__=="__main__": main()
