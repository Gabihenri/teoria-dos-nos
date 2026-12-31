#!/usr/bin/env python3
"""Triangulação de uma superfície abstrata de gênero 1 com uma borda.

Construção: toro quadrangular periódico 4x4, dividido em triângulos,
com a remoção do interior de uma face. O resultado é uma triangulação
de um toro perfurado (V=16, E=48, F=31, chi=-1, b=1, g=1).

A realização em R^3 abaixo é apenas uma visualização no toro padrão.
A curva triangular de bordo NÃO é o nó trevo. O script não constrói
uma superfície de Seifert espacial do trevo nem prova isotopia.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict, deque
from math import cos, pi, sin
from pathlib import Path

N = 4
REMOVED_FACE = (0, 1, 5)


def vid(i: int, j: int) -> int:
    return (i % N) * N + (j % N)


def build_mesh():
    faces = []
    for i in range(N):
        for j in range(N):
            a, b = vid(i, j), vid(i + 1, j)
            c, d = vid(i + 1, j + 1), vid(i, j + 1)
            faces.extend([(a, b, c), (a, c, d)])
    target = tuple(sorted(REMOVED_FACE))
    removed = next(k for k, f in enumerate(faces) if tuple(sorted(f)) == target)
    del faces[removed]
    return list(range(N * N)), faces


def edge_data(faces):
    incidence = defaultdict(list)
    for fi, (a, b, c) in enumerate(faces):
        for u, v in ((a, b), (b, c), (c, a)):
            incidence[tuple(sorted((u, v)))].append((fi, u, v))
    return incidence


def boundary_components(boundary_edges):
    graph = defaultdict(list)
    for u, v in boundary_edges:
        graph[u].append(v)
        graph[v].append(u)
    unseen = set(graph)
    components = []
    while unseen:
        start = min(unseen)
        q = [start]
        unseen.remove(start)
        component = []
        while q:
            u = q.pop()
            component.append(u)
            for v in graph[u]:
                if v in unseen:
                    unseen.remove(v)
                    q.append(v)
        components.append(component)
    return components, graph


def audit():
    vertices, faces = build_mesh()
    incidence = edge_data(faces)
    boundary = [e for e, uses in incidence.items() if len(uses) == 1]
    assert all(len(uses) in (1, 2) for uses in incidence.values())
    assert len(vertices) == 16
    assert len(incidence) == 48
    assert len(faces) == 31
    chi = len(vertices) - len(incidence) + len(faces)
    components, graph = boundary_components(boundary)
    assert len(boundary) == 3
    assert len(components) == 1
    assert all(len(graph[v]) == 2 for v in graph)
    assert chi == -1
    genus = (2 - len(components) - chi) // 2
    assert 2 - len(components) - chi == 2 * genus
    assert genus == 1

    # Verifica conectividade do 1-esqueleto.
    adjacency = defaultdict(set)
    for u, v in incidence:
        adjacency[u].add(v)
        adjacency[v].add(u)
    reached, queue = {0}, deque([0])
    while queue:
        u = queue.popleft()
        for v in adjacency[u] - reached:
            reached.add(v)
            queue.append(v)
    assert len(reached) == len(vertices)

    # A orientação induzida pelas faces deve cancelar em toda aresta interna.
    for edge, uses in incidence.items():
        if len(uses) == 2:
            _, u1, v1 = uses[0]
            _, u2, v2 = uses[1]
            assert (u1, v1) == (v2, u2), f"Orientação incompatível na aresta {edge}"

    return {"V": len(vertices), "E": len(incidence), "F": len(faces),
            "chi": chi, "boundary_edges": len(boundary),
            "boundary_components": len(components), "genus": genus,
            "boundary_vertices": components[0], "vertices": vertices,
            "faces": faces, "incidence": incidence}


def coordinates():
    pts = {}
    R, r = 2.0, 0.65
    for i in range(N):
        for j in range(N):
            u, v = 2 * pi * i / N, 2 * pi * j / N
            pts[vid(i, j)] = ((R + r * cos(v)) * cos(u),
                              (R + r * cos(v)) * sin(u),
                              r * sin(v))
    return pts


def export_obj(path: str, data: dict):
    pts = coordinates()
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Abstract punctured-torus mesh; boundary is NOT the trefoil.\n")
        for v in data["vertices"]:
            x, y, z = pts[v]
            f.write(f"v {x:.9f} {y:.9f} {z:.9f}\n")
        for a, b, c in data["faces"]:
            f.write(f"f {a+1} {b+1} {c+1}\n")
    print(f"Malha OBJ salva: {path}")


def plot_mesh(path: str, data: dict):
    try:
        import matplotlib.pyplot as plt
        from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    except ImportError as exc:
        raise SystemExit("Instale matplotlib para --plot: pip install matplotlib") from exc
    pts = coordinates()
    polygons = [[pts[v] for v in face] for face in data["faces"]]
    fig = plt.figure(figsize=(9, 7))
    ax = fig.add_subplot(111, projection="3d")
    mesh = Poly3DCollection(polygons, alpha=0.72, linewidths=0.8)
    ax.add_collection3d(mesh)
    boundary = data["boundary_vertices"]
    # Ordena o ciclo de bordo, sem assumir que sua ordem é o nó trevo.
    inc = defaultdict(list)
    for u, v in [e for e, uses in data["incidence"].items() if len(uses) == 1]:
        inc[u].append(v); inc[v].append(u)
    cycle = [boundary[0]]
    prev, cur = None, cycle[0]
    while True:
        nxt = next(v for v in inc[cur] if v != prev)
        if nxt == cycle[0]:
            break
        cycle.append(nxt); prev, cur = cur, nxt
    ring = [pts[v] for v in cycle + [cycle[0]]]
    ax.plot([p[0] for p in ring], [p[1] for p in ring],
            [p[2] for p in ring], linewidth=3)
    allp = list(pts.values())
    ax.set_xlim(min(p[0] for p in allp), max(p[0] for p in allp))
    ax.set_ylim(min(p[1] for p in allp), max(p[1] for p in allp))
    ax.set_zlim(min(p[2] for p in allp), max(p[2] for p in allp))
    ax.set_box_aspect((1, 1, 0.5))
    ax.set_title("Toro perfurado triangulado — modelo abstrato, não o trevo")
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    print(f"Visualização salva: {path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plot", action="store_true")
    parser.add_argument("--obj", default="")
    parser.add_argument("--output", default="toro-perfurado-triangulado.png")
    args = parser.parse_args()
    data = audit()
    print("AUDITORIA DA MALHA TRIANGULADA")
    print(f"V={data['V']}; E={data['E']}; F={data['F']}")
    print(f"chi=V-E+F={data['chi']}")
    print(f"arestas de bordo={data['boundary_edges']}")
    print(f"componentes de bordo={data['boundary_components']}")
    print(f"gênero={data['genus']}")
    print("RESULTADO: PASSOU (toro abstrato perfurado, orientado).")
    print("RESSALVA: a fronteira não é identificada com o trevo.")
    if args.obj:
        export_obj(args.obj, data)
    if args.plot:
        plot_mesh(args.output, data)


if __name__ == "__main__":
    main()
