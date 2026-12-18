#!/usr/bin/env python3
"""Compare marked dual multigraphs of finite disk-patch records."""
import json
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data" / "dual_face_adjacency_fixtures_AH7_465.json"


def validate(p):
    required = {"ports", "strands", "faces", "boundary_face_by_interval", "external_face", "internal_edges"}
    if not isinstance(p, dict) or set(p) != required:
        raise ValueError("Patch fields do not match AH.7.465 schema")
    ports, strands, faces = p["ports"], p["strands"], p["faces"]
    if not isinstance(ports, list) or len(ports) < 2 or any(not isinstance(x, str) or not x for x in ports) or len(set(ports)) != len(ports):
        raise ValueError("Boundary ports must be nonempty and unique")
    used, pairs = [], []
    for pair in strands:
        if not isinstance(pair, list) or len(pair) != 2 or pair[0] == pair[1] or any(x not in ports for x in pair):
            raise ValueError("Invalid terminal pair")
        used.extend(pair)
        pairs.append(tuple(sorted(pair)))
    if len(used) != len(set(used)) or set(used) != set(ports) or len(pairs) != len(set(pairs)):
        raise ValueError("Strands must pair every port exactly once")
    if not isinstance(faces, list) or not faces or any(not isinstance(x, str) or not x for x in faces) or len(set(faces)) != len(faces):
        raise ValueError("Face labels must be nonempty and unique")
    incidence = p["boundary_face_by_interval"]
    if not isinstance(incidence, list) or len(incidence) != len(ports) or any(x not in faces for x in incidence):
        raise ValueError("Every boundary interval must reference a listed face")
    external = p["external_face"]
    if external not in faces:
        raise ValueError("External face must be listed")
    edges = p["internal_edges"]
    if not isinstance(edges, list):
        raise ValueError("Internal dual edges must be a list")
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 2 or any(x not in faces for x in edge):
            raise ValueError("Internal dual edge must reference two listed faces")
    return ports, frozenset(pairs), faces, incidence, external, edges


def cyclic_equal(a, b):
    if len(a) != len(b) or set(a) != set(b):
        return False
    n = len(a)
    return any(all(a[i] == b[(i + k) % n] for i in range(n)) for k in range(n))


def boundary_signature(face, ports, incidence):
    return frozenset(ports[i] for i, f in enumerate(incidence) if f == face)


def dual_counter(edges, mapping=None):
    if mapping is None:
        mapping = {}
    return Counter(tuple(sorted((mapping.get(a, a), mapping.get(b, b)))) for a, b in edges)


def find_face_isomorphism(a, b):
    pa, ma, fa, ia, xa, ea = validate(a)
    pb, mb, fb, ib, xb, eb = validate(b)
    if not cyclic_equal(pa, pb) or ma != mb or len(fa) != len(fb):
        return None
    if len(ea) != len(eb):
        return None
    sig_a = {f: boundary_signature(f, pa, ia) for f in fa}
    sig_b = {f: boundary_signature(f, pb, ib) for f in fb}
    if Counter(sig_a.values()) != Counter(sig_b.values()):
        return None
    groups = defaultdict(list)
    for f in fb:
        groups[sig_b[f]].append(f)
    source_groups = defaultdict(list)
    for f in fa:
        source_groups[sig_a[f]].append(f)
    ordered_sigs = sorted(source_groups, key=lambda s: (len(source_groups[s]), sorted(s)))
    candidate_lists = []
    source_lists = []
    for sig in ordered_sigs:
        srcs = source_groups[sig]
        tgts = groups[sig]
        if xa in srcs:
            if xb not in tgts:
                return None
            srcs = [xa] + [x for x in srcs if x != xa]
            tgts = [xb] + [x for x in tgts if x != xb]
        elif xb in tgts:
            return None
        source_lists.append(srcs)
        candidate_lists.append(list(permutations(tgts)))
    for choices in product(*candidate_lists):
        mapping = {}
        for srcs, tgts in zip(source_lists, choices):
            mapping.update(zip(srcs, tgts))
        if mapping.get(xa) != xb:
            continue
        mapped_edges = dual_counter(ea, mapping)
        target_edges = dual_counter(eb)
        if mapped_edges == target_edges:
            return mapping
    return None


def certify(before, after):
    pa, ma, fa, ia, xa, ea = validate(before)
    pb, mb, fb, ib, xb, eb = validate(after)
    mapping = find_face_isomorphism(before, after)
    return {
        "boundary_order_preserved": cyclic_equal(pa, pb),
        "terminal_matching_preserved": ma == mb,
        "face_count_preserved": len(fa) == len(fb),
        "internal_dual_edge_count_preserved": len(ea) == len(eb),
        "marked_dual_isomorphic": mapping is not None,
        "face_bijection": mapping,
        "certified": mapping is not None,
        "comparison": "face labels ignored; external face, boundary interval incidence, dual-edge multiplicity and loops preserved"
    }


def main():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert data["fixtures_are_synthetic"] is True
    for case in data["cases"]:
        result = certify(case["before"], case["after"])
        assert result["certified"] is case["expected"], case["name"]
    print(f"Validated {len(data['cases'])} synthetic marked-dual comparisons.")


if __name__ == "__main__":
    main()
