#!/usr/bin/env python3
"""AH.7.467: audit monotonicity of active slopes in AH.466 lower envelopes."""
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7466", HERE / "verify_stage583cz3ah7_466_secondary_lower_envelopes.py"
)
AH466 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH466)


def _slopes(lines):
    return sorted({Fraction(line[1]) for line in lines}, reverse=True)


def _audit_side(cells, events):
    ordered = []
    for cell in cells:
        ordered.append({
            "position": Fraction(cell["sample"]),
            "slopes": _slopes(cell["active_lines"]),
            "kind": "open_cell",
        })
    for event in events:
        ordered.append({
            "position": Fraction(event["delta"]),
            "slopes": _slopes(event["left_active_lines"]),
            "kind": "event_left_limit",
        })
        ordered.append({
            "position": Fraction(event["delta"]),
            "slopes": _slopes(event["right_active_lines"]),
            "kind": "event_right_limit",
        })
    ordered.sort(key=lambda x: (x["position"], 0 if x["kind"] in ("open_cell", "event_left_limit") else 1))
    # Compare the actual ordered open-cell slopes separately; event one-sided limits
    # are included as additional exact witnesses around each breakpoint.
    violations = []
    for left, right in zip(ordered, ordered[1:]):
        if left["position"] <= right["position"] and left["slopes"] and right["slopes"]:
            if min(left["slopes"]) < max(right["slopes"]):
                violations.append({
                    "left": {"position": str(left["position"]), "slopes": [str(x) for x in left["slopes"]], "kind": left["kind"]},
                    "right": {"position": str(right["position"]), "slopes": [str(x) for x in right["slopes"]], "kind": right["kind"]},
                })
    return ordered, violations


def verify():
    result = AH466.verify()
    edge_audits = []
    total_events = 0
    for row in result["edge_results"]:
        sides = {}
        for side in ("left", "right"):
            points, violations = _audit_side(
                row[f"{side}_secondary_open_cells"],
                row[f"{side}_secondary_switches"],
            )
            sides[side] = {
                "ordered_active_slope_witnesses": [
                    {"position": str(p["position"]), "slopes": [str(x) for x in p["slopes"]], "kind": p["kind"]}
                    for p in points
                ],
                "violation_count": len(violations),
                "violations": violations,
                "secondary_switch_count": len(row[f"{side}_secondary_switches"]),
                "distinct_candidate_slopes": len({
                    Fraction(m)
                    for cell in row[f"{side}_secondary_open_cells"]
                    for _, m in cell["active_lines"]
                }),
            }
            total_events += sides[side]["secondary_switch_count"]
        edge_audits.append({"edge": row["edge"], "sides": sides})
    violations = sum(side["violation_count"] for edge in edge_audits for side in edge["sides"].values())
    return {
        "edge_count": len(edge_audits),
        "secondary_switch_count": total_events,
        "monotonicity_violation_count": violations,
        "edge_audits": edge_audits,
        "theorem": "For a finite lower envelope of affine functions, active slopes are nonincreasing as the parameter increases.",
        "scope": "Exact rational audit of the secondary envelopes computed in AH.466.",
        "interpretation_limit": "This is a property of the lexicographic spanning-tree optimization on the auxiliary weighted graph, not a knot/link invariant.",
    }


if __name__ == "__main__":
    data = verify()
    print(json.dumps(data, sort_keys=True))
    if data["monotonicity_violation_count"]:
        raise SystemExit("Active-slope monotonicity violated")
