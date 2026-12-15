#!/usr/bin/env python3
"""Audit non-regular incidences in the truncated Borromean face-pairing quotient."""
from collections import Counter, defaultdict
from itertools import combinations
import re

FACES = ("012", "013", "023", "123")
ROWS = (
    ("3(013)", "1(012)", "1(013)", "5(132)"),
    ("0(013)", "0(023)", "2(021)", "4(132)"),
    ("1(032)", "3(023)", "3(021)", "6(321)"),
    ("2(032)", "0(012)", "2(013)", "7(132)"),
    ("7(013)", "5(012)", "5(013)", "1(132)"),
    ("4(013)", "4(023)", "6(021)", "0(132)"),
    ("5(032)", "7(023)", "7(021)", "2(321)"),
    ("6(032)", "4(012)", "6(013)", "3(132)"),
)

def parse(entry):
    m = re.fullmatch(r"(\\d+)\\(([0-3]{3})\\)", entry)
    if not m or len(set(m.group(2))) != 3:
        raise ValueError(f"invalid pairing: {entry}")
    return int(m.group(1)), m.group(2)

def face_map(face, image):
    result = {int(a): int(b) for a, b in zip(face, image)}
    result[next(v for v in range(4) if str(v) not in face)] = next(
        v for v in range(4) if str(v) not in image
    )
    return result

class DSU:
    def __init__(self, items):
        self.parent = {x: x for x in items}
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a
    def groups(self):
        out = defaultdict(list)
        for x in self.parent:
            out[self.find(x)].append(x)
        return list(out.values())

def main():
    pairings, maps = {}, {}
    for t, row in enumerate(ROWS):
        assert len(row) == 4
        for f, raw in zip(FACES, row):
            target, image = parse(raw)
            pairings[t, f] = (target, image)
            maps[t, f] = face_map(f, image)

    for (t, f), (tt, image) in pairings.items():
        tf = "".join(sorted(image))
        back_t, back_image = pairings[tt, tf]
        assert back_t == t
        back = face_map(tf, back_image)
        forward = maps[t, f]
        assert all(back[forward[v]] == v for v in range(4))

    local_vertices = [
        (t, u, v) for t in range(8) for u in range(4)
        for v in range(4) if u != v
    ]
    short_edges = [
        (t, u, tuple(sorted((v, w))))
        for t in range(8) for u in range(4)
        for v, w in combinations([x for x in range(4) if x != u], 2)
    ]
    long_edges = [
        (t, tuple(sorted((u, v))))
        for t in range(8) for u, v in combinations(range(4), 2)
    ]
    vd, ed = DSU(local_vertices), DSU(short_edges + long_edges)

    paired_faces = 0
    for (t, f), (tt, image) in pairings.items():
        tf = "".join(sorted(image))
        if (t, f) >= (tt, tf):
            continue
        paired_faces += 1
        mp, fv = maps[t, f], list(map(int, f))
        for u in fv:
            for v in fv:
                if u != v:
                    vd.union((t, u, v), (tt, mp[u], mp[v]))
        for u in fv:
            other = [x for x in fv if x != u]
            ed.union((t, u, tuple(sorted(other))),
                     (tt, mp[u], tuple(sorted(mp[x] for x in other))))
        for u, v in combinations(fv, 2):
            ed.union((t, tuple(sorted((u, v)))),
                     (tt, tuple(sorted((mp[u], mp[v])))))
    assert paired_faces == 16

    vgroups, egroups = vd.groups(), ed.groups()
    vclass = {x: i for i, g in enumerate(vgroups) for x in g}
    eclass = {x: i for i, g in enumerate(egroups) for x in g}

    loop_occurrences = []
    for e in short_edges + long_edges:
        if len(e) == 3:
            t, u, pair = e
            v, w = pair
            ends = ((t, u, v), (t, u, w))
        else:
            t, pair = e
            u, v = pair
            ends = ((t, u, v), (t, v, u))
        if vclass[ends[0]] == vclass[ends[1]]:
            loop_occurrences.append(e)

    face_edges = {}
    for t in range(8):
        for u in range(4):
            other = [x for x in range(4) if x != u]
            face_edges[t, "T", u] = [
                ((t, u, tuple(sorted((v, w)))),
                 ((t, u, v), (t, u, w)))
                for v, w in combinations(other, 2)
            ]
        for f in FACES:
            fv, data = list(map(int, f)), []
            for u in fv:
                other = [x for x in fv if x != u]
                data.append(((t, u, tuple(sorted(other))),
                             ((t, u, other[0]), (t, u, other[1]))))
            for u, v in combinations(fv, 2):
                data.append(((t, tuple(sorted((u, v)))),
                             ((t, u, v), (t, v, u))))
            face_edges[t, "H", f] = data

    degenerate_hexagons = []
    for face, data in face_edges.items():
        if face[1] != "H":
            continue
        gv = [vclass[v] for _, ends in data for v in ends]
        ge = [eclass[e] for e, _ in data]
        if len(set(gv)) != 6 or len(set(ge)) != 6:
            degenerate_hexagons.append(
                (face, len(set(gv)), len(set(ge)))
            )

    flags = []
    for t in range(8):
        for typ, labels in (("T", range(4)), ("H", FACES)):
            for label in labels:
                face = (t, typ, label)
                for edge, ends in face_edges[face]:
                    for vertex in ends:
                        flags.append((vclass[vertex], eclass[edge], face, t))
    multiplicity = Counter(flags)
    repeated_flag_excess = sum(n - 1 for n in multiplicity.values())

    assert len(vgroups) == 16
    assert len(egroups) == 56
    assert len(loop_occurrences) == 8
    assert len(degenerate_hexagons) == 8
    assert all(nv == 4 and ne == 5 for _, nv, ne in degenerate_hexagons)
    assert repeated_flag_excess == 32

    print("Reciprocal face-pairing maps: PASS")
    print("Global vertex orbits:", len(vgroups))
    print("Global edge orbits:", len(egroups))
    print("Local edge occurrences with identified endpoints:", len(loop_occurrences))
    print("Hexagon occurrences with repeated quotient incidences:", len(degenerate_hexagons))
    print("Each such hexagon: 4 quotient vertices and 5 quotient edges across 6 sides")
    print("Repeated naive global barycentric flag chains:", repeated_flag_excess)
    print("Conclusion: quotient face-orbit data is NOT a regular CW face poset.")
    print("No global simplicial complex or boundary matrices are claimed.")

if __name__ == "__main__":
    main()
