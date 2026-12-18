#!/usr/bin/env python3
"""Structural validator for AH.7.460 G2 diagram transcription format."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "g2_reconstruction_template_L3.json"

def opposite_pairs(cyclic):
    return {frozenset((cyclic[0], cyclic[2])), frozenset((cyclic[1], cyclic[3]))}

def validate(d):
    assert d["protocol"] == "AH.7.460"
    assert d["status"] in {"not_started", "in_progress", "frozen"}
    assert isinstance(d["independent_transcription_frozen"], bool)
    crossing_ids = [c["id"] for c in d["crossings"]]
    assert len(crossing_ids) == len(set(crossing_ids))
    known_ports = set()
    for c in d["crossings"]:
        cyc = c["cyclic_ports"]
        assert len(cyc) == 4 and len(set(cyc)) == 4
        assert not (set(cyc) & known_ports)
        known_ports.update(cyc)
        pairs = opposite_pairs(cyc)
        over = frozenset(c["over_pair"]) if c.get("over_pair") else None
        under = frozenset(c["under_pair"]) if c.get("under_pair") else None
        if over is not None or under is not None:
            assert over in pairs and under in pairs and over != under
            assert over | under == set(cyc)
        assert c["evidence_status"] in {"observed", "derived", "ambiguous", "unreadable"}
        assert 0.0 <= c["confidence"] <= 1.0
        if c["evidence_status"] in {"ambiguous", "unreadable"}:
            assert c.get("over_pair") is None and c.get("under_pair") is None
    edge_ids = [e["id"] for e in d["edges"]]
    assert len(edge_ids) == len(set(edge_ids))
    used = []
    for e in d["edges"]:
        ends = e["ends"]
        assert len(ends) == 2 and ends[0] != ends[1]
        used.extend(ends)
    assert len(used) == len(set(used)), "A port/endpoint is consumed more than once"
    allowed = known_ports | {x["id"] for x in d["endpoints"]}
    assert set(used) <= allowed
    assert d["external_comparison"]["external_ledger_used_to_fill_missing_data"] is False
    if d["independent_transcription_frozen"]:
        assert d["status"] == "frozen"
    return True

def main():
    validate(json.loads(DATA.read_text(encoding="utf-8")))
    print("AH.7.460 template valid; empty transcription, no topology certificate claimed.")

if __name__ == "__main__":
    main()
