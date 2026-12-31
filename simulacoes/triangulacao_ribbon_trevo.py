#!/usr/bin/env python3
"""Triangulação explícita do espessamento ribbon de dois discos e três bandas.

Cada disco é um hexágono com três lados de fixação alternados. Cada banda
é um retângulo; seus lados curtos são colados aos lados de fixação dos
hexágonos com reversão de orientação. A colagem produz uma superfície
abstrata orientável com uma componente de fronteira.

Importante: esta construção não posiciona os polígonos no espaço R^3 e
não incorpora a informação de cruzamento do diagrama do trevo. Logo,
não é uma realização espacial da superfície de Seifert do trevo.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import json


class UnionFind:
    def __init__(self):
        self.parent = {}

    def add(self, x):
        self.parent[x] = x

    def find(self, x):
        p = self.parent[x]
        if p != x:
            self.parent[x] = self.find(p)
        return self.parent[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def build_polygons():
    polygons = {}
    uf = UnionFind()
    for name in ("D0", "D1"):
        polygons[name] = [(name, i) for i in range(6)]
    for k in range(3):
        polygons[f"B{k}"] = [(f"B{k}", i) for i in range(4)]
    for polygon in polygons.values():
        for vertex in polygon:
            uf.add(vertex)

    # Lado de fixação k do disco: 2k -> 2k+1.
    # Cada lado curto da banda é colado com orientação invertida.
    for k in range(3):
        band = f"B{k}"
        disk0, disk1 = polygons["D0"], polygons["D1"]
        uf.union((band, 0), disk0[(2 * k + 1) % 6])
        uf.union((band, 1), disk0[(2 * k) % 6])
        uf.union((band, 2), disk1[(2 * k + 1) % 6])
        uf.union((band, 3), disk1[(2 * k) % 6])

    roots = sorted({uf.find(v) for poly in polygons.values() for v in poly}, key=str)
    ids = {root: i for i, root in enumerate(roots)}
    quotient = {v: ids[uf.find(v)] for poly in polygons.values() for v in poly}
    return polygons, quotient


def triangulate():
    polygons, quotient = build_polygons()
    triangles = []
    next_vertex = len(set(quotient.values()))
    for name, polygon in polygons.items():
        ring = [quotient[v] for v in polygon]
        center = next_vertex
        next_vertex += 1
        for i in range(len(ring)):
            triangles.append((center, ring[i], ring[(i + 1) % len(ring)]))
    return next_vertex, triangles, quotient, polygons


def edge_incidence(triangles):
    incidence = defaultdict(list)
    for fi, (a, b, c) in enumerate(triangles):
        for u, v in ((a, b), (b, c), (c, a)):
            incidence[tuple(sorted((u, v)))].append((fi, u, v))
    return incidence


def boundary_cycles(boundary_edges):
    graph = defaultdict(list)
    for u, v in boundary_edges:
        graph[u].append(v)
        graph[v].append(u)
    assert all(len(neighbors) == 2 for neighbors in graph.values())
    unseen = set(graph)
    cycles = []
    while unseen:
        start = min(unseen)
        cycle = [start]
        unseen.remove(start)
        previous, current = None, start
        while True:
            candidates = [x for x in graph[current] if x != previous]
            nxt = candidates[0]
            if nxt == start:
                break
            assert nxt in unseen, "A fronteira não é união disjunta de ciclos."
            unseen.remove(nxt)
            cycle.append(nxt)
            previous, current = current, nxt
        cycles.append(cycle)
    return cycles


def audit():
    vertex_count, triangles, quotient, polygons = triangulate()
    incidence = edge_incidence(triangles)
    assert all(len(uses) in (1, 2) for uses in incidence.values())
    boundary = [edge for edge, uses in incidence.items() if len(uses) == 1]
    # Faces orientadas devem induzir orientações opostas nas arestas internas.
    for edge, uses in incidence.items():
        if len(uses) == 2:
            _, u1, v1 = uses[0]
            _, u2, v2 = uses[1]
            assert (u1, v1) == (v2, u2), f"Falha de orientação na aresta {edge}"

    cycles = boundary_cycles(boundary)
    V, E, F = vertex_count, len(incidence), len(triangles)
    chi = V - E + F
    b = len(cycles)
    assert (V, E, F, len(boundary), b, chi) == (17, 42, 24, 12, 1, -1)
    genus_numerator = 2 - b - chi
    assert genus_numerator % 2 == 0
    genus = genus_numerator // 2
    assert genus == 1

    # Connectivity of the triangulation's 1-skeleton.
    adjacency = defaultdict(set)
    for u, v in incidence:
        adjacency[u].add(v)
        adjacency[v].add(u)
    reached, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adjacency[u] - reached:
            reached.add(v)
            stack.append(v)
    assert len(reached) == V

    return {"V": V, "E": E, "F": F, "chi": chi, "b": b,
            "boundary_edges": len(boundary), "g": genus,
            "boundary_cycle": cycles[0], "triangles": triangles,
            "quotient": quotient}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", default="", help="exporta a triangulação combinatória em JSON")
    args = parser.parse_args()
    data = audit()
    print("TRIANGULAÇÃO DO ESPESSAMENTO RIBBON")
    print(f"V={data['V']}; E={data['E']}; F={data['F']}")
    print(f"chi=V-E+F={data['chi']}; b={data['b']}; gênero={data['g']}")
    print(f"arestas de fronteira={data['boundary_edges']}")
    print(f"ciclo de fronteira (IDs abstratos)={data['boundary_cycle']}")
    print("orientabilidade: PASSOU")
    print("conectividade: PASSOU")
    print("RESULTADO: PASSOU (superfície ribbon abstrata).")
    print("RESSALVA: sem embedding em R^3 e sem identificação espacial da fronteira com o trevo.")
    if args.json:
        payload = {k: data[k] for k in ("V", "E", "F", "chi", "b",
                                        "boundary_edges", "g", "boundary_cycle",
                                        "triangles")}
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        print(f"JSON salvo: {args.json}")


if __name__ == "__main__":
    main()
