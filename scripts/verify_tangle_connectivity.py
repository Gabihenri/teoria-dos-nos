#!/usr/bin/env python3
"""Validate connectivity/orientation of a supplied finite tangle diagram.

This is a generic data-integrity checker. It does not transcribe G2 or prove
planarity/isotopy. Every crossing dart and boundary port must occur at exactly
one arc endpoint; oriented arcs must run from OUT to IN.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


def validate(data: object) -> list[str]:
    if not isinstance(data, dict):
        return ["document root must be an object"]
    crossings = data.get("crossings")
    ports = data.get("boundary_ports")
    arcs = data.get("arcs")
    if not isinstance(crossings, list) or not isinstance(ports, list) or not isinstance(arcs, list):
        return ["crossings, boundary_ports, and arcs must be lists"]

    errors: list[str] = []
    crossing_ids = [c.get("id") for c in crossings if isinstance(c, dict)]
    if len(crossing_ids) != len(crossings) or not all(
        isinstance(x, str) and x.strip() for x in crossing_ids
    ):
        errors.append("every crossing needs a non-empty string ID")
    elif len(crossing_ids) != len(set(crossing_ids)):
        errors.append("crossing IDs must be unique")

    port_ids = [p.get("id") for p in ports if isinstance(p, dict)]
    if len(port_ids) != len(ports) or not all(
        isinstance(x, str) and x.strip() for x in port_ids
    ):
        errors.append("every boundary port needs a non-empty string ID")
    elif len(port_ids) != len(set(port_ids)):
        errors.append("boundary port IDs must be unique")
    if errors:
        return errors

    expected_endpoints: set[tuple[str, str, str]] = set()
    for crossing in crossings:
        cid = crossing["id"]
        darts = crossing.get("darts")
        strands = crossing.get("strands")
        over = crossing.get("over_strand")
        sign = crossing.get("sign")
        if not isinstance(darts, list) or len(darts) != 4 or not all(
            isinstance(d, str) and d.strip() for d in darts
        ) or len(set(darts)) != 4:
            errors.append(f"{cid}: exactly four distinct non-empty dart IDs are required")
            continue
        for dart in darts:
            expected_endpoints.add(("crossing", cid, dart))
        if not isinstance(strands, list) or len(strands) != 2:
            errors.append(f"{cid}: exactly two strand pairs are required")
        else:
            valid_pairs = all(
                isinstance(pair, list) and len(pair) == 2
                and all(isinstance(d, str) and d in darts for d in pair)
                and pair[0] != pair[1]
                for pair in strands
            )
            if not valid_pairs:
                errors.append(f"{cid}: each strand must pair two distinct incident darts")
            elif set(strands[0]) & set(strands[1]) or set(strands[0]) | set(strands[1]) != set(darts):
                errors.append(f"{cid}: strand pairs must partition the four darts")
            elif over not in strands:
                errors.append(f"{cid}: over_strand must equal one of the two strand pairs")
        if type(sign) is not int or sign not in (-1, 1):
            errors.append(f"{cid}: sign must be integer +1 or -1")

    for port in ports:
        if port.get("orientation") not in ("IN", "OUT"):
            errors.append(f"{port['id']}: boundary orientation must be IN or OUT")
        expected_endpoints.add(("boundary", port["id"], ""))

    seen: dict[tuple[str, str, str], int] = {}
    crossing_dart_flows: dict[tuple[str, str, str], str] = {}
    arc_ids: set[str] = set()
    for arc in arcs:
        if not isinstance(arc, dict):
            errors.append("every arc must be an object")
            continue
        aid = arc.get("id")
        if not isinstance(aid, str) or not aid.strip() or aid in arc_ids:
            errors.append("arc IDs must be unique non-empty strings")
            continue
        arc_ids.add(aid)
        endpoints = arc.get("endpoints")
        if not isinstance(endpoints, list) or len(endpoints) != 2:
            errors.append(f"{aid}: arc must have exactly two endpoints")
            continue
        normalized = []
        flows = []
        for endpoint in endpoints:
            if not isinstance(endpoint, dict):
                errors.append(f"{aid}: endpoint must be an object")
                continue
            kind = endpoint.get("kind")
            flow = endpoint.get("flow")
            valid_flow = flow in ("IN", "OUT")
            flows.append(flow if valid_flow else None)
            if not valid_flow:
                errors.append(f"{aid}: endpoint flow must be IN or OUT")
            if kind == "crossing":
                cid = endpoint.get("crossing_id")
                did = endpoint.get("dart_id")
                if not isinstance(cid, str) or not cid.strip() or not isinstance(did, str) or not did.strip():
                    errors.append(f"{aid}: crossing endpoint needs string crossing_id and dart_id")
                    continue
                key = (kind, cid, did)
            elif kind == "boundary":
                pid = endpoint.get("port_id")
                if not isinstance(pid, str) or not pid.strip():
                    errors.append(f"{aid}: boundary endpoint needs a non-empty string port_id")
                    continue
                key = (kind, pid, "")
                declared_port = next((p for p in ports if p["id"] == endpoint.get("port_id")), None)
                if declared_port is not None and flow != declared_port.get("orientation"):
                    errors.append(f"{aid}: boundary endpoint flow disagrees with port orientation")
            else:
                errors.append(f"{aid}: endpoint kind must be crossing or boundary")
                continue
            normalized.append(key)
            if key not in expected_endpoints:
                errors.append(f"{aid}: endpoint {key} is not declared")
            seen[key] = seen.get(key, 0) + 1
            if kind == "crossing" and valid_flow:
                crossing_dart_flows[key] = flow
        if len(normalized) == 2 and normalized[0] == normalized[1]:
            errors.append(f"{aid}: an arc cannot pair an endpoint with itself")
        if len(flows) == 2 and set(flows) != {"IN", "OUT"}:
            errors.append(f"{aid}: oriented arc must connect one OUT endpoint to one IN endpoint")

    # At each crossing, the two darts belonging to one oriented strand must
    # have opposite local flow: one enters the crossing and one leaves it.
    # Arc-level OUT->IN checks alone do not enforce this vertex condition.
    for crossing in crossings:
        cid = crossing["id"]
        strands = crossing.get("strands")
        if not isinstance(strands, list) or len(strands) != 2:
            continue
        for index, pair in enumerate(strands):
            if not isinstance(pair, list) or len(pair) != 2 or not all(
                isinstance(dart, str) and dart.strip() for dart in pair
            ):
                continue
            flows = [crossing_dart_flows.get(("crossing", cid, dart)) for dart in pair]
            # Missing/invalid incidences are reported by the endpoint checks below.
            if all(flow in ("IN", "OUT") for flow in flows) and set(flows) != {"IN", "OUT"}:
                errors.append(
                    f"{cid}: strand pair {index + 1} must have one IN dart and one OUT dart"
                )

    for endpoint in expected_endpoints:
        count = seen.get(endpoint, 0)
        if count != 1:
            errors.append(f"endpoint {endpoint} occurs {count} times; expected exactly once")
    for endpoint in seen:
        if endpoint not in expected_endpoints:
            errors.append(f"undeclared endpoint used: {endpoint}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read JSON: {exc}")
        return 2
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS: tangle connectivity and arc orientation are internally consistent")
    print("INFO: connectivity only; planarity and Reidemeister isotopy are not certified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
