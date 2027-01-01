#!/usr/bin/env python3
"""AH.7.628-C15: test when opposite-ray candidate relations form partial matchings."""
from collections import Counter, defaultdict, deque
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7627_c15_local_continuation_candidates.py"))
MODELS = base["MODELS"]
records = base["records"]
germ_class = base["germ_class"]


def candidate_graph(rows):
    by_vertex = defaultdict(list)
    for edge, slot, vertex, direction in rows:
        by_vertex[vertex].append(((edge, slot), direction))
    result = {}
    for vertex, germs in by_vertex.items():
        ids = [g[0] for g in germs]
        assert len(ids) == len(set(ids)), ("duplicate incidence", vertex)
        adjacency = {g: set() for g in ids}
        for (a, u), (b, v) in combinations(germs, 2):
            if germ_class(u, v) == "opposite-ray":
                assert a != b or a != b  # incidences are distinct slots even for quotient loops
                adjacency[a].add(b)
                adjacency[b].add(a)
        # Undirected simple graph; candidate relation is symmetric and irreflexive.
        assert all(g not in ns for g, ns in adjacency.items())
        assert all(g in adjacency[h] for g, ns in adjacency.items() for h in ns)
        result[vertex] = adjacency
    return result


def component_sizes(adjacency):
    unseen = set(adjacency)
    sizes = []
    while unseen:
        root = unseen.pop()
        todo = [root]
        size = 0
        while todo:
            g = todo.pop()
            size += 1
            for h in adjacency[g]:
                if h in unseen:
                    unseen.remove(h)
                    todo.append(h)
        sizes.append(size)
    return tuple(sorted(sizes))


def main():
    models = vertices = germs = candidate_edges = matching_vertices = ambiguous_vertices = 0
    degree_hist = Counter()
    component_hist = Counter()
    for name, (H, a) in MODELS.items():
        graph = candidate_graph(records(H))
        for vertex, adjacency in graph.items():
            degrees = [len(ns) for ns in adjacency.values()]
            degree_hist.update(degrees)
            sizes = component_sizes(adjacency)
            component_hist.update(sizes)
            is_matching = all(d <= 1 for d in degrees)
            matching_vertices += int(is_matching)
            ambiguous_vertices += int(not is_matching)
            candidate_edges += sum(degrees) // 2
            germs += len(adjacency)
            vertices += 1
        models += 1
        print(f"{name}: {len(graph)} vertices; partial-matching vertices={sum(all(len(ns)<=1 for ns in g.values()) for g in graph.values())}; ambiguous vertices={sum(any(len(ns)>1 for ns in g.values()) for g in graph.values())}.")
    print(f"PASS: {models} models; {vertices} quotient vertices; {germs} endpoint germs; {candidate_edges} opposite-ray candidate edges.")
    print(f"Candidate degree histogram: {dict(sorted(degree_hist.items()))}.")
    print(f"Connected-component size histogram: {dict(sorted(component_hist.items()))}.")
    print(f"Vertices whose candidate graph is a partial matching: {matching_vertices}; vertices with ambiguity: {ambiguous_vertices}.")
    print("Conclusion: the opposite-ray relation is a finite undirected simple graph on endpoint incidences; it is a partial matching exactly at vertices where every germ has candidate degree at most one.")
    print("Scope: finite AH.583 enumeration only; no claim that candidate edges are topological continuations or that the local link is complete.")


if __name__ == "__main__":
    main()
