#!/usr/bin/env python3
"""Validate local oriented crossing decorations under the AH.7.468 sign convention."""
import json
from pathlib import Path

FIXTURES=Path(__file__).resolve().parents[1]/"data"/"oriented_crossing_fixtures_AH7_468.json"


def validate_crossing(c):
    required={"id","cyclic_darts","over_darts","under_darts","over_outgoing","under_outgoing","sign"}
    if not isinstance(c,dict) or set(c)!=required:
        raise ValueError("Invalid crossing schema")
    cycle=c["cyclic_darts"]
    if not isinstance(cycle,list) or len(cycle)!=4 or len(set(cycle))!=4:
        raise ValueError("Crossing must have four distinct cyclic darts")
    over,under=c["over_darts"],c["under_darts"]
    if not isinstance(over,list) or not isinstance(under,list) or len(over)!=2 or len(under)!=2:
        raise ValueError("Over and under strands must each contain two darts")
    if set(over)&set(under) or set(over)|set(under)!=set(cycle):
        raise ValueError("Over/under strands must partition the four darts")
    pos={d:i for i,d in enumerate(cycle)}
    if (pos[over[1]]-pos[over[0]])%4!=2 or (pos[under[1]]-pos[under[0]])%4!=2:
        raise ValueError("Each strand must use opposite cyclic darts")
    if c["over_outgoing"] not in over or c["under_outgoing"] not in under:
        raise ValueError("Each outgoing dart must belong to its strand")
    io,iu=pos[c["over_outgoing"]],pos[c["under_outgoing"]]
    delta=(iu-io)%4
    if delta not in (1,3):
        raise ValueError("Oriented strand directions do not define a transverse crossing")
    computed=1 if delta==1 else -1
    if c["sign"] not in (-1,1) or c["sign"]!=computed:
        raise ValueError(f"Declared crossing sign disagrees with AH.7.468 convention; expected {computed}")
    return {"crossing_id":c["id"],"sign":computed,"over_darts":over,"under_darts":under,
            "outgoing_darts":{"over":c["over_outgoing"],"under":c["under_outgoing"]},
            "cyclic_order":cycle,"valid":True}


def validate_diagram(crossings):
    if not isinstance(crossings,list) or not crossings:
        raise ValueError("Diagram must contain at least one crossing")
    ids=[c.get("id") if isinstance(c,dict) else None for c in crossings]
    if any(not isinstance(x,str) or not x for x in ids) or len(set(ids))!=len(ids):
        raise ValueError("Crossing identifiers must be unique nonempty strings")
    return [validate_crossing(c) for c in crossings]


def main():
    data=json.loads(FIXTURES.read_text())
    assert data["fixtures_are_synthetic"] is True
    for case in data["cases"]:
        try:
            validate_crossing(case["crossing"])
            actual=True
        except ValueError:
            actual=False
        assert actual is case["expected"],case["name"]
    validate_diagram([data["cases"][0]["crossing"],data["cases"][1]["crossing"]])
    print(f"Validated {len(data['cases'])} synthetic crossing-decoration cases.")


if __name__=="__main__": main()
