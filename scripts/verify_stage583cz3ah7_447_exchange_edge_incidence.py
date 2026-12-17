#!/usr/bin/env python3
"""AH.7.447: independently certify the link between class changes and MST symmetric-difference edges."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load():
    path = HERE / "verify_stage583cz3ah7_446_pair_class_transitions.py"
    spec = importlib.util.spec_from_file_location("ah7447_ah7446", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH446 = _load()

def _edge(edge):
    a, b = edge
    return tuple(sorted((int(a), int(b))))

def verify():
    result = AH446.verify()
    selected = {_edge(e) for e in result["selected_tree"]}
    alternative = {_edge(e) for e in result["alternative_tree"]}
    symmetric_difference = selected ^ alternative
    if symmetric_difference != {(0, 1), (2, 3)}:
        raise AssertionError(f"unexpected MST symmetric difference: {sorted(symmetric_difference)}")

    records = result["pair_records"]
    incident = []
    nonincident = []
    for row in records:
        pair = {_edge(e) for e in row["edges"]}
        touches_exchange = bool(pair & symmetric_difference)
        target = incident if touches_exchange else nonincident
        target.append(row)

    changed = [row for row in records if row["class_changed"]]
    changed_incident = [row for row in changed if {_edge(e) for e in row["edges"]} & symmetric_difference]
    changed_nonincident = [row for row in changed if row not in changed_incident]
    incident_preserved = [row for row in incident if not row["class_changed"]]
    expected_exception = {(0, 1), (2, 3)}

    if len(records) != 153:
        raise AssertionError("expected 153 unique edge pairs")
    if len(incident) != 33 or len(nonincident) != 120:
        raise AssertionError("symmetric-difference incidence partition changed")
    if len(changed) != 32 or len(changed_incident) != 32 or changed_nonincident:
        raise AssertionError("class changes are not exactly supported on exchange-edge incidence")
    if len(incident_preserved) != 1 or {_edge(e) for e in incident_preserved[0]["edges"]} != expected_exception:
        raise AssertionError("the unique incident class-preserving pair changed")
    if any(row["class_changed"] for row in nonincident):
        raise AssertionError("a nonincident pair changed class")
    if sum(row["scenario_count"] for row in records) != 578:
        raise AssertionError("scenario conservation failed")

    return {
        "pair_count": len(records),
        "symmetric_difference_edges": [list(e) for e in sorted(symmetric_difference)],
        "incident_pair_count": len(incident),
        "nonincident_pair_count": len(nonincident),
        "changed_pair_count": len(changed),
        "changed_incident_pair_count": len(changed_incident),
        "changed_nonincident_pair_count": len(changed_nonincident),
        "incident_preserved_pair_count": len(incident_preserved),
        "exceptional_pair": [list(e) for e in sorted(expected_exception)],
        "scenario_count": sum(row["scenario_count"] for row in records),
        "scope": "Exact finite-census incidence certificate for the two examined primary MSTs; not a causal or universal theorem."
    }

if __name__ == "__main__":
    print(verify())
