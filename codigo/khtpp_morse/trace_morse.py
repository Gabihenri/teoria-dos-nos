"""Reproduce cut data and boundary connectivity of kht++ Morse words."""
from __future__ import annotations
from dataclasses import dataclass
import re
from typing import Iterable

TOKEN = re.compile(r"([xylru])(\d+)\Z")

@dataclass(frozen=True)
class SliceState:
    token: str
    top_orientation: tuple[int, ...]
    bottom_orientation: tuple[int, ...]

@dataclass(frozen=True)
class MorseTrace:
    slices: tuple[SliceState, ...]
    boundary_components: tuple[tuple[str, ...], ...]

    @property
    def cuts(self) -> tuple[tuple[int, ...], ...]:
        if not self.slices:
            return ()
        return (self.slices[0].top_orientation,) + tuple(
            item.bottom_orientation for item in self.slices
        )

    @property
    def widths(self) -> tuple[int, ...]:
        return tuple(map(len, self.cuts))

    @property
    def bottom_orientation(self) -> tuple[int, ...]:
        return self.cuts[-1]

class _DSU:
    def __init__(self) -> None:
        self.parent: dict[tuple[int, int], tuple[int, int]] = {}

    def find(self, x: tuple[int, int]) -> tuple[int, int]:
        self.parent.setdefault(x, x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: tuple[int, int], b: tuple[int, int]) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra

def parse_word(word: str) -> tuple[tuple[str, int], ...]:
    parsed = []
    for token in word.split("."):
        match = TOKEN.fullmatch(token)
        if not match:
            raise ValueError(f"invalid Morse slice: {token!r}")
        parsed.append((match.group(1), int(match.group(2))))
    return tuple(parsed)

def trace_morse(word: str, top_orientation: Iterable[int]) -> MorseTrace:
    """Read top-to-bottom; return all cut orientations and boundary pairing.

    x/y exchange adjacent positions; l inserts (0,1), r inserts (1,0)
    at the lower cut; u joins/removes two adjacent upper endpoints.
    """
    initial = tuple(top_orientation)
    if not initial or any(bit not in (0, 1) for bit in initial):
        raise ValueError("top_orientation must be a nonempty 0/1 sequence")
    parsed = parse_word(word)
    cuts = [initial]
    states = []
    for op, index in parsed:
        top = cuts[-1]
        bottom = list(top)
        if op in ("x", "y"):
            if index + 1 >= len(top):
                raise ValueError(f"{op}{index} exceeds cut width {len(top)}")
            bottom[index], bottom[index + 1] = bottom[index + 1], bottom[index]
        elif op == "l":
            if index > len(top):
                raise ValueError(f"l{index} exceeds cut width {len(top)}")
            bottom[index:index] = [0, 1]
        elif op == "r":
            if index > len(top):
                raise ValueError(f"r{index} exceeds cut width {len(top)}")
            bottom[index:index] = [1, 0]
        else:
            if index + 1 >= len(top):
                raise ValueError(f"u{index} exceeds cut width {len(top)}")
            if top[index] == top[index + 1]:
                raise ValueError(f"u{index} has incompatible orientations")
            del bottom[index:index + 2]
        lower = tuple(bottom)
        states.append(SliceState(f"{op}{index}", top, lower))
        cuts.append(lower)

    dsu = _DSU()
    for level, (op, index) in enumerate(parsed):
        top_width = len(cuts[level])
        if op in ("x", "y"):
            for j in range(top_width):
                target = index + 1 if j == index else index if j == index + 1 else j
                dsu.union((level, j), (level + 1, target))
        elif op in ("l", "r"):
            for j in range(top_width):
                target = j if j < index else j + 2
                dsu.union((level, j), (level + 1, target))
            dsu.union((level + 1, index), (level + 1, index + 1))
        else:
            for j in range(top_width):
                if j not in (index, index + 1):
                    target = j if j < index else j - 2
                    dsu.union((level, j), (level + 1, target))
            dsu.union((level, index), (level, index + 1))

    boundary = {}
    last = len(parsed)
    for j in range(len(cuts[0])):
        boundary.setdefault(dsu.find((0, j)), []).append(f"top{j}")
    for j in range(len(cuts[-1])):
        boundary.setdefault(dsu.find((last, j)), []).append(f"bottom{j}")
    components = tuple(sorted(tuple(sorted(group)) for group in boundary.values()))
    return MorseTrace(tuple(states), components)
