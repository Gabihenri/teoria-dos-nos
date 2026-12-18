#!/usr/bin/env python3
"""Verify oriented cyclic boundary order and terminal matching for disk patches."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data" / "boundary_order_fixtures_AH7_463.json"


def validate_patch(patch):
    if not isinstance(patch, dict) or set(patch) != {"ports", "strands"}:
        raise ValueError("Patch must contain exactly ports and strands")
    ports, strands = patch["ports"], patch["strands"]
    if not isinstance(ports, list) or len(ports) < 2:
        raise ValueError("Boundary must contain at least two ports")
    if any(not isinstance(p, str) or not p for p in ports):
        raise ValueError("Port labels must be nonempty strings")
    if len(ports) != len(set(ports)):
        raise ValueError("Boundary port labels must be unique")
    if not isinstance(strands, list):
        raise ValueError("Strands must be a list of terminal pairs")
    used = []
    pairs = []
    for pair in strands:
        if not isinstance(pair, list) or len(pair) != 2 or pair[0] == pair[1]:
            raise ValueError("Every strand must pair two distinct ports")
        if pair[0] not in ports or pair[1] not in ports:
            raise ValueError("Strand references a port outside the boundary")
        used.extend(pair)
        pairs.append(tuple(sorted(pair)))
    if len(used) != len(set(used)) or set(used) != set(ports):
        raise ValueError("Strands must pair every boundary port exactly once")
    if len(pairs) != len(set(pairs)):
        raise ValueError("Duplicate terminal pair")
    return ports, frozenset(pairs)


def same_oriented_cyclic_order(a, b):
    if len(a) != len(b) or set(a) != set(b):
        return False
    n = len(a)
    return any(all(a[i] == b[(i + shift) % n] for i in range(n))
               for shift in range(n))


def certify(before, after):
    ports_a, pairs_a = validate_patch(before)
    ports_b, pairs_b = validate_patch(after)
    order_ok = same_oriented_cyclic_order(ports_a, ports_b)
    matching_ok = pairs_a == pairs_b
    return {
        "boundary_order_preserved": order_ok,
        "terminal_matching_preserved": matching_ok,
        "certified": order_ok and matching_ok,
        "orientation_policy": "preserve oriented cyclic order modulo rotation"
    }


def main():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert data["fixtures_are_synthetic"] is True
    for case in data["cases"]:
        result = certify(case["before"], case["after"])
        assert result["certified"] is case["expected"], case["name"]
    print(f"Validated {len(data['cases'])} synthetic boundary-preservation cases.")


if __name__ == "__main__":
    main()
