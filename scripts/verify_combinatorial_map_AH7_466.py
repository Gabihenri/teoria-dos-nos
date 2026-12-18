#!/usr/bin/env python3
"""Exhaustive marked isomorphism test for small oriented combinatorial maps."""
import json
from itertools import permutations, product
from pathlib import Path

FIXTURES = Path(__file__).resolve().parents[1] / "data" / "combinatorial_map_fixtures_AH7_466.json"


def validate(m):
    if not isinstance(m, dict) or set(m) != {"darts", "alpha", "sigma", "boundary", "external_face_dart"}:
        raise ValueError("Invalid map schema")
    d = m["darts"]
    if not isinstance(d, list) or not d or len(set(d)) != len(d) or any(not isinstance(x, str) or not x for x in d):
        raise ValueError("Darts must be unique nonempty labels")
    D = set(d)
    for name in ("alpha", "sigma"):
        p = m[name]
        if not isinstance(p, dict) or set(p) != D or set(p.values()) != D:
            raise ValueError(f"{name} must be a permutation of all darts")
    a, s = m["alpha"], m["sigma"]
    if any(a[a[x]] != x or a[x] == x for x in d):
        raise ValueError("alpha must be a fixed-point-free involution")
    b = m["boundary"]
    if not isinstance(b, list) or not b:
        raise ValueError("Boundary must be a nonempty cyclic list")
    ports, bdarts = [], []
    for item in b:
        if not isinstance(item, dict) or set(item) != {"port", "dart"}:
            raise ValueError("Invalid boundary item")
        ports.append(item["port"]); bdarts.append(item["dart"])
    if len(set(ports)) != len(ports) or len(set(bdarts)) != len(bdarts) or any(x not in D for x in bdarts):
        raise ValueError("Boundary ports and darts must be unique and darts must exist")
    if m["external_face_dart"] not in D:
        raise ValueError("External-face dart is not in the map")
    phi = {x: s[a[x]] for x in d}
    cycles, seen = [], set()
    for x in d:
        if x not in seen:
            cyc, y = [], x
            while y not in seen:
                seen.add(y); cyc.append(y); y = phi[y]
            if y != x:
                raise ValueError("Face permutation cycle malformed")
            cycles.append(tuple(cyc))
    return d, a, s, b, phi, cycles


def cyclic_port_order(b1, b2):
    p, q = [x["port"] for x in b1], [x["port"] for x in b2]
    if len(p) != len(q) or set(p) != set(q):
        return False
    return any(all(p[i] == q[(i+k) % len(q)] for i in range(len(p))) for k in range(len(q)))


def marked_isomorphism(m1, m2):
    d1, a1, s1, b1, phi1, faces1 = validate(m1)
    d2, a2, s2, b2, phi2, faces2 = validate(m2)
    if len(d1) != len(d2) or not cyclic_port_order(b1, b2):
        return None
    boundary_targets = {}
    for shift in range(len(b2)):
        rotated = b2[shift:] + b2[:shift]
        if [x["port"] for x in b1] != [x["port"] for x in rotated]:
            continue
        fixed = {x["dart"]: y["dart"] for x, y in zip(b1, rotated)}
        if len(set(fixed.values())) != len(fixed):
            continue
        remaining1 = [x for x in d1 if x not in fixed]
        remaining2 = [x for x in d2 if x not in fixed.values()]
        for perm in permutations(remaining2):
            f = dict(fixed); f.update(zip(remaining1, perm))
            external_face_darts = set()
            z = m2["external_face_dart"]
            while z not in external_face_darts:
                external_face_darts.add(z)
                z = phi2[z]
            if f[m1["external_face_dart"]] not in external_face_darts:
                continue
            if all(f[a1[x]] == a2[f[x]] and f[s1[x]] == s2[f[x]] for x in d1):
                return f
    return None


def certify(m1, m2):
    validate(m1); validate(m2)
    f = marked_isomorphism(m1, m2)
    return {"isomorphic": f is not None, "dart_bijection": f,
            "preserves_alpha_sigma": f is not None,
            "face_cycles_derived_from_phi_sigma_alpha": True,
            "convention": "phi = sigma o alpha",
            "scope": "finite oriented combinatorial map with marked cyclic boundary and external-face dart"}


def main():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert data["fixtures_are_synthetic"] is True
    for c in data["cases"]:
        assert certify(c["before"], c["after"])["isomorphic"] is c["expected"], c["name"]
    print(f"Validated {len(data['cases'])} synthetic combinatorial-map cases.")


if __name__ == "__main__":
    main()
