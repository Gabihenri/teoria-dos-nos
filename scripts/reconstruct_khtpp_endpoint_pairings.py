#!/usr/bin/env python3
"""Reconstruct endpoint connectivity from kht++ tangle words.

This is a combinatorial audit of the kht++ Morse encoding. It follows the
cut operations in Tangle::Tangle in sources/modules/Tangles.cpp:
x/y swap adjacent strands, l/r insert a cap pair, and u joins/removes
an adjacent pair. Crossing over/under data does not change connectivity.
"""

from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class TangleInput:
    word: str
    top_orientations: tuple[int, ...]


EXAMPLES = {
    "T_4_1": TangleInput(
        "r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0",
        (1, 0),
    ),
    "T_b": TangleInput(
        "l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1."
        "l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2",
        (1, 1),
    ),
}


def parse_word(word: str) -> list[tuple[str, int]]:
    slices = []
    for token in word.split("."):
        if len(token) < 2 or token[0] not in "xylru":
            raise ValueError(f"Invalid slice token: {token!r}")
        index_text = token[1:]
        if not index_text.isdigit():
            raise ValueError(f"Invalid slice index: {token!r}")
        slices.append((token[0], int(index_text)))
    return slices


def connected_components(edges: list[tuple[str, str]]) -> list[set[str]]:
    graph: dict[str, set[str]] = defaultdict(set)
    for left, right in edges:
        graph[left].add(right)
        graph[right].add(left)

    result = []
    seen = set()
    for vertex in graph:
        if vertex in seen:
            continue
        component = set()
        stack = [vertex]
        seen.add(vertex)
        while stack:
            current = stack.pop()
            component.add(current)
            for neighbor in graph[current]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        result.append(component)
    return result


def boundary_pairings(components: list[set[str]]) -> list[tuple[str, str]]:
    pairings = []
    for component in components:
        boundary = sorted(
            vertex for vertex in component
            if vertex.startswith("T") or vertex.startswith("B")
        )
        if len(boundary) != 2:
            raise AssertionError(
                f"Expected two boundary endpoints in each arc, got {boundary}"
            )
        pairings.append((boundary[0], boundary[1]))
    return sorted(pairings)


def reconstruct(name: str, data: TangleInput) -> dict:
    slots = [f"T{i}" for i in range(len(data.top_orientations))]
    orientations = list(data.top_orientations)
    cuts = [tuple(orientations)]
    edges: list[tuple[str, str]] = []
    cap_counter = 0

    for op, index in parse_word(data.word):
        if op in ("x", "y"):
            if index + 1 >= len(slots):
                raise IndexError(f"{op}{index} outside current cut")
            slots[index], slots[index + 1] = slots[index + 1], slots[index]
            orientations[index], orientations[index + 1] = (
                orientations[index + 1],
                orientations[index],
            )
        elif op in ("l", "r"):
            if index > len(slots):
                raise IndexError(f"{op}{index} outside current cut")
            left = f"{op}{index}_{cap_counter}a"
            right = f"{op}{index}_{cap_counter}b"
            cap_counter += 1
            edges.append((left, right))
            pair = [0, 1] if op == "l" else [1, 0]
            slots[index:index] = [left, right]
            orientations[index:index] = pair
        elif op == "u":
            if index + 1 >= len(slots):
                raise IndexError(f"u{index} outside current cut")
            if orientations[index] == orientations[index + 1]:
                raise AssertionError(
                    f"u{index} joins equal orientations in {name}: "
                    f"{orientations}"
                )
            edges.append((slots[index], slots[index + 1]))
            del slots[index:index + 2]
            del orientations[index:index + 2]
        cuts.append(tuple(orientations))

    bottom = [f"B{i}" for i in range(len(slots))]
    edges.extend(zip(slots, bottom))
    components = connected_components(edges)
    pairings = boundary_pairings(components)

    return {
        "name": name,
        "cuts": cuts,
        "bottom_slots": slots,
        "bottom_orientations": tuple(orientations),
        "pairings": pairings,
        "components": components,
    }


def main() -> None:
    for name, data in EXAMPLES.items():
        result = reconstruct(name, data)
        print(name)
        print("  top orientations:", "".join(map(str, data.top_orientations)))
        print("  bottom orientations:",
              "".join(map(str, result["bottom_orientations"])))
        print("  number of cuts:", len(result["cuts"]))
        print("  boundary pairings:")
        for first, second in result["pairings"]:
            print(f"    {first} -- {second}")

    assert reconstruct("T_4_1", EXAMPLES["T_4_1"])["pairings"] == [
        ("B0", "B1"),
        ("T0", "T1"),
    ]
    assert reconstruct("T_b", EXAMPLES["T_b"])["pairings"] == [
        ("B0", "T0"),
        ("B1", "T1"),
    ]


if __name__ == "__main__":
    main()
