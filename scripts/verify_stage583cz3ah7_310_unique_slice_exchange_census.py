#!/usr/bin/env python3
"""AH.7.310: census of essential vertices in unique external slices (5x5)."""
from collections import Counter, deque
from itertools import combinations, combinations_with_replacement
from functools import reduce
from operator import or_


def union_subset(generators, subset):
    result = 0
    while subset:
        bit = subset & -subset
        result |= generators[bit.bit_length() - 1]
        subset ^= bit
    return result


def is_connected(generators):
    seen, stack = 1, [0]
    while stack:
        i = stack.pop()
        for j in range(len(generators)):
            if not (seen >> j) & 1 and generators[i] & generators[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(generators)) - 1


def component_count(vertices, adjacency):
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        queue = [unseen.pop()]
        while queue:
            vertex = queue.pop()
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    queue.append(neighbor)
    return count


def audit():
    examined = admissible = families_with_double = 0
    incidences = 0
    q_hist = Counter()
    essential_hist = Counter()
    topology_hist = Counter()
    essential_components_hist = Counter()
    essential_cycle_rank_hist = Counter()
    max_essential = 0
    graph_disconnected = 0
    nonempty_essential_disconnected = 0
    two_vertex_edge_cases = 0
    witness = None

    for generators in combinations_with_replacement(range(1, 32), 5):
        examined += 1
        if reduce(or_, generators, 0) != 31 or not is_connected(generators):
            continue
        if not any(
            (generators[i] & generators[j]).bit_count() >= 2
            for i, j in combinations(range(5), 2)
        ):
            continue
        admissible += 1

        image = [union_subset(generators, subset) for subset in range(32)]
        fibres = {}
        for subset, union in enumerate(image):
            fibres.setdefault(union, []).append(subset)

        doubles = []
        for y, representatives in fibres.items():
            if len(representatives) != 2:
                continue
            difference = representatives[0] ^ representatives[1]
            if not difference or difference & (difference - 1):
                continue
            toggle = difference.bit_length() - 1
            lower = representatives[0] & ~(1 << toggle)
            doubles.append((y, lower, toggle))

        if doubles:
            families_with_double += 1

        for y, lower, toggle in doubles:
            internal_mask = lower | (1 << toggle)
            external_indices = [
                index for index in range(5)
                if not (internal_mask >> index) & 1
            ]
            outside_mask = 31 ^ internal_mask

            for z in fibres:
                if y & z != y:
                    continue
                outside_target = z & ~y
                slices = []
                for choice in range(1 << len(external_indices)):
                    external = 0
                    outside_union = 0
                    for bit, index in enumerate(external_indices):
                        if (choice >> bit) & 1:
                            external |= 1 << index
                            outside_union |= generators[index] & ~y
                    if outside_union == outside_target:
                        slices.append(external)

                if len(slices) != 1:
                    continue
                external = slices[0]
                internal_indices = [
                    index for index in range(5)
                    if (internal_mask >> index) & 1
                ]
                covers = []
                for choice in range(1 << len(internal_indices)):
                    internal = 0
                    for bit, index in enumerate(internal_indices):
                        if (choice >> bit) & 1:
                            internal |= 1 << index
                    if image[internal | external] == z:
                        covers.append(internal)

                incidences += 1
                cover_set = set(covers)
                essential = [
                    cover for cover in covers
                    if (cover >> toggle) & 1
                    and (cover ^ (1 << toggle)) not in cover_set
                ]

                adjacency = {
                    cover: [
                        other for other in covers
                        if (cover ^ other).bit_count() == 1
                    ]
                    for cover in covers
                }
                essential_adjacency = {
                    cover: [
                        other for other in essential
                        if (cover ^ other).bit_count() == 1
                    ]
                    for cover in essential
                }
                edges = sum(map(len, adjacency.values())) // 2
                essential_edges = (
                    sum(map(len, essential_adjacency.values())) // 2
                )
                components = (
                    component_count(essential, essential_adjacency)
                    if essential else 0
                )
                cycle_rank = (
                    essential_edges - len(essential) + components
                    if essential else 0
                )

                q_hist[len(covers)] += 1
                essential_hist[len(essential)] += 1
                topology_hist[
                    (len(covers), len(essential), components,
                     essential_edges, cycle_rank)
                ] += 1
                essential_components_hist[components] += 1
                essential_cycle_rank_hist[cycle_rank] += 1
                max_essential = max(max_essential, len(essential))
                graph_disconnected += component_count(covers, adjacency) != 1
                nonempty_essential_disconnected += (
                    bool(essential) and components != 1
                )
                two_vertex_edge_cases += (
                    len(essential) == 2 and essential_edges == 1
                )

                if (
                    witness is None and len(essential) == 2
                    and essential_edges == 1
                ):
                    witness = {
                        "generators_masks": list(generators),
                        "Y_mask": y,
                        "lower_mask": lower,
                        "toggle_index_zero_based": toggle,
                        "Z_mask": z,
                        "unique_external_slice_mask": external,
                        "internal_cover_masks": sorted(covers),
                        "essential_cover_masks": sorted(essential),
                    }

    return {
        "multisets_examined": examined,
        "connected_covering_C4_families": admissible,
        "families_with_double_fibres": families_with_double,
        "unique_external_slice_incidences": incidences,
        "internal_cover_count_distribution": dict(sorted(q_hist.items())),
        "essential_vertex_count_distribution": dict(sorted(essential_hist.items())),
        "topology_distribution_q_ess_components_edges_cycle_rank": {
            str(key): value for key, value in sorted(topology_hist.items())
        },
        "essential_component_count_distribution": dict(
            sorted(essential_components_hist.items())
        ),
        "essential_cycle_rank_distribution": dict(
            sorted(essential_cycle_rank_hist.items())
        ),
        "maximum_essential_vertices": max_essential,
        "full_exchange_graph_disconnected_cases": graph_disconnected,
        "nonempty_essential_subgraph_disconnected_cases": (
            nonempty_essential_disconnected
        ),
        "two_essential_vertices_joined_by_one_edge_cases": two_vertex_edge_cases,
        "representative_two_vertex_witness": witness,
    }


if __name__ == "__main__":
    result = audit()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_families"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["unique_external_slice_incidences"] == 534290
    assert result["internal_cover_count_distribution"] == {
        2: 428050, 3: 50460, 4: 49280, 6: 1140, 7: 630, 8: 4590, 16: 140
    }
    assert result["essential_vertex_count_distribution"] == {
        0: 482060, 1: 51090, 2: 1140
    }
    assert result["maximum_essential_vertices"] == 2
    assert result["full_exchange_graph_disconnected_cases"] == 0
    assert result["nonempty_essential_subgraph_disconnected_cases"] == 0
    assert result["essential_cycle_rank_distribution"] == {0: 534290}
    assert result["two_essential_vertices_joined_by_one_edge_cases"] == 1140
    print(result)
