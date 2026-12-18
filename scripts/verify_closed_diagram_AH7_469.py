#!/usr/bin/env python3
"""Reconstruct oriented closed components and signed Gauss words."""
import json
from pathlib import Path
try:
    from .verify_oriented_crossing_AH7_468 import validate_crossing
except ImportError:  # direct script execution from the scripts directory
    from verify_oriented_crossing_AH7_468 import validate_crossing

FIXTURE=Path(__file__).resolve().parents[1]/"data"/"closed_diagram_fixtures_AH7_469.json"


def reconstruct(diagram):
    if not isinstance(diagram,dict) or set(diagram)!={"crossings","arcs"}:
        raise ValueError("Closed diagram schema must contain crossings and arcs only")
    crossings,arcs=diagram["crossings"],diagram["arcs"]
    if not isinstance(crossings,list) or not crossings:
        raise ValueError("A nonempty crossing list is required")
    if not isinstance(arcs,list) or not arcs:
        raise ValueError("A nonempty arc list is required")
    by_id={}
    for c in crossings:
        result=validate_crossing(c)
        cid=result["crossing_id"]
        if cid in by_id: raise ValueError("Crossing identifiers must be unique")
        by_id[cid]=c
    outgoing={}
    incoming={}
    endpoint_seen=set()
    arc_ids=set()
    for arc in arcs:
        if not isinstance(arc,dict) or set(arc)!={"id","source","target"}:
            raise ValueError("Each arc must contain id, source and target")
        aid=arc["id"]
        if not isinstance(aid,str) or not aid or aid in arc_ids:
            raise ValueError("Arc identifiers must be unique nonempty strings")
        arc_ids.add(aid)
        for side,table in (("source",outgoing),("target",incoming)):
            ep=arc[side]
            if not isinstance(ep,dict) or set(ep)!={"crossing_id","dart_id"}:
                raise ValueError(f"{aid}: malformed {side} endpoint")
            key=(ep["crossing_id"],ep["dart_id"])
            if key[0] not in by_id or key[1] not in by_id[key[0]]["cyclic_darts"]:
                raise ValueError(f"{aid}: undeclared crossing dart {key}")
            if key in endpoint_seen: raise ValueError(f"Crossing dart endpoint reused: {key}")
            endpoint_seen.add(key)
            table[key]=aid
    all_darts={(cid,d) for cid,c in by_id.items() for d in c["cyclic_darts"]}
    if endpoint_seen!=all_darts:
        missing=sorted(all_darts-endpoint_seen)
        raise ValueError(f"Every crossing dart must occur exactly once as an arc endpoint; missing={missing}")
    # Each source must be the designated outgoing dart; each target the incoming dart.
    for cid,c in by_id.items():
        for pair_name,pair,out_name in (
            ("over",c["over_darts"],c["over_outgoing"]),
            ("under",c["under_darts"],c["under_outgoing"])
        ):
            entry=next(d for d in pair if d!=out_name)
            if (cid,out_name) not in outgoing or (cid,entry) not in incoming:
                raise ValueError(f"{cid}: {pair_name} strand must have one outgoing source and one incoming target")
    arc_target={}
    for arc in arcs:
        s=(arc["source"]["crossing_id"],arc["source"]["dart_id"])
        t=(arc["target"]["crossing_id"],arc["target"]["dart_id"])
        c=by_id[s[0]]
        designated={c["over_outgoing"],c["under_outgoing"]}
        if s[1] not in designated:
            raise ValueError(f"Arc {arc['id']} source is not an outgoing crossing dart")
        tc=by_id[t[0]]
        incoming_darts={d for pair,out in ((tc["over_darts"],tc["over_outgoing"]),(tc["under_darts"],tc["under_outgoing"])) for d in pair if d!=out}
        if t[1] not in incoming_darts:
            raise ValueError(f"Arc {arc['id']} target is not an incoming crossing dart")
        arc_target[s]=t
    # Transition: incoming dart -> opposite outgoing dart in its strand -> arc target.
    transition={}
    token={}
    for cid,c in by_id.items():
        for strand,pair,out,role in (
            ("over",c["over_darts"],c["over_outgoing"],"O"),
            ("under",c["under_darts"],c["under_outgoing"],"U")
        ):
            entry=next(d for d in pair if d!=out)
            start=(cid,entry); exit_=(cid,out)
            if exit_ not in arc_target: raise ValueError(f"Missing outgoing arc at {exit_}")
            transition[start]=arc_target[exit_]
            token[start]={"crossing":cid,"strand":role,"sign":c["sign"],"entry_dart":entry,"exit_dart":out}
    if set(transition)!=set(token): raise ValueError("Incomplete strand transition map")
    unseen=set(transition)
    components=[]
    while unseen:
        seed=min(unseen)
        current=seed
        cycle=[]
        while current not in cycle:
            if current not in unseen and current!=seed:
                raise ValueError("Transition orbits overlap before closing")
            cycle.append(current)
            unseen.discard(current)
            current=transition[current]
        if current!=seed:
            raise ValueError("Transition orbit entered a previously visited state")
        visits=[token[x] for x in cycle]
        # Deterministic rotation only; orientation is never reversed.
        rotations=[visits[i:]+visits[:i] for i in range(len(visits))]
        visits=min(rotations,key=lambda r:tuple((v["crossing"],v["entry_dart"]) for v in r))
        components.append(visits)
    components.sort(key=lambda comp:tuple((v["crossing"],v["entry_dart"]) for v in comp))
    all_visits=[v for comp in components for v in comp]
    counts={cid:sum(v["crossing"]==cid for v in all_visits) for cid in by_id}
    if any(n!=2 for n in counts.values()):
        raise ValueError(f"Each crossing must occur exactly twice in the Gauss word; counts={counts}")
    return {
        "component_count":len(components),
        "crossing_count":len(by_id),
        "components":components,
        "signed_oriented_gauss_words":[[
            {"crossing":v["crossing"],"over_under":v["strand"],"sign":v["sign"]}
            for v in comp] for comp in components]
    }


def main():
    data=json.loads(FIXTURE.read_text())
    assert data["fixtures_are_synthetic"] is True
    result=reconstruct(data["diagram"])
    print(json.dumps(result,indent=2))


if __name__=="__main__": main()
