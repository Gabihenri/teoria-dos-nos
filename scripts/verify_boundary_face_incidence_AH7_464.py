#!/usr/bin/env python3
"""Certify boundary-face incidence signatures for finite disk-patch records."""
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data" / "boundary_face_incidence_fixtures_AH7_464.json"


def validate_patch(patch):
    required = {"ports", "strands", "faces", "boundary_face_by_interval", "external_face"}
    if not isinstance(patch, dict) or set(patch) != required:
        raise ValueError("Patch fields do not match the AH.7.464 schema")
    ports, strands = patch["ports"], patch["strands"]
    if not isinstance(ports, list) or len(ports) < 2:
        raise ValueError("Boundary must contain at least two ports")
    if any(not isinstance(p, str) or not p for p in ports) or len(ports) != len(set(ports)):
        raise ValueError("Boundary port labels must be nonempty and unique")
    if not isinstance(strands, list):
        raise ValueError("Strands must be a list")
    used, pairs = [], []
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

    faces = patch["faces"]
    if not isinstance(faces, list) or not faces:
        raise ValueError("Faces must be a nonempty list")
    if any(not isinstance(f, str) or not f for f in faces) or len(faces) != len(set(faces)):
        raise ValueError("Face labels must be nonempty and unique")
    incidence = patch["boundary_face_by_interval"]
    if not isinstance(incidence, list) or len(incidence) != len(ports):
        raise ValueError("One incident face is required for each boundary interval")
    if any(face not in faces for face in incidence):
        raise ValueError("Boundary interval references an unknown face")
    external = patch["external_face"]
    if external not in faces:
        raise ValueError("External face must be listed")
    return ports, frozenset(pairs), faces, incidence, external


def same_oriented_cyclic_order(a, b):
    if len(a) != len(b) or set(a) != set(b):
        return False
    n = len(a)
    return any(all(a[i] == b[(i + shift) % n] for i in range(n))
               for shift in range(n))


def face_signatures(ports, faces, incidence):
    by_face = {face: set() for face in faces}
    for i, face in enumerate(incidence):
        by_face[face].add(ports[i])
    return {face: frozenset(interval_starts) for face, interval_starts in by_face.items()}


def certify(before, after):
    pa, ma, fa, ia, xa = validate_patch(before)
    pb, mb, fb, ib, xb = validate_patch(after)
    order_ok = same_oriented_cyclic_order(pa, pb)
    matching_ok = ma == mb
    sig_a, sig_b = face_signatures(pa, fa, ia), face_signatures(pb, fb, ib)
    multiset_a = Counter(sig_a.values())
    multiset_b = Counter(sig_b.values())
    incidence_ok = multiset_a == multiset_b
    outer_ok = sig_a[xa] == sig_b[xb]
    return {
        "boundary_order_preserved": order_ok,
        "terminal_matching_preserved": matching_ok,
        "face_incidence_multiset_preserved": incidence_ok,
        "external_face_incidence_preserved": outer_ok,
        "face_count_preserved": len(fa) == len(fb),
        "certified": order_ok and matching_ok and incidence_ok and outer_ok and len(fa) == len(fb),
        "comparison": "face labels ignored; interval starts are boundary-port labels; cyclic order modulo rotation"
    }


def main():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert data["fixtures_are_synthetic"] is True
    for case in data["cases"]:
        result = certify(case["before"], case["after"])
        assert result["certified"] is case["expected"], case["name"]
    print(f"Validated {len(data['cases'])} synthetic boundary-face incidence cases.")


if __name__ == "__main__":
    main()
