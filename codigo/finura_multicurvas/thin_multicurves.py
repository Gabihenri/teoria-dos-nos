"""Exact combinatorics for the line-set model in KWZ, Thin Links and Conway Spheres.

The grading convention is normalized by the base slope 0 and its lift 0.
Slopes are strings accepted by fractions.Fraction (for example "3/5"),
or the literal "inf" for the projective slope 1/0.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable, Literal

Group = Literal["Z", "Z/2"]


def slope_key(slope: str) -> tuple[int, Fraction]:
    """Exact counter-clockwise order on RP^1 starting at slope 0."""
    if slope == "inf":
        return (1, Fraction(0))
    value = Fraction(slope)
    if value >= 0:
        return (0, value)
    return (2, value)


@dataclass(frozen=True)
class Line:
    slope: str
    grading: int
    epsilon: int  # 0 = rational, 1 = special

    def __post_init__(self) -> None:
        if self.epsilon not in (0, 1):
            raise ValueError("epsilon must be 0 (rational) or 1 (special)")
        if self.slope != "inf":
            Fraction(self.slope)


def normalize(lines: Iterable[Line], group: Group = "Z") -> tuple[Line, ...]:
    """Normalize gradings; for Z/2 remove duplicate projected lines."""
    if group not in ("Z", "Z/2"):
        raise ValueError("group must be 'Z' or 'Z/2'")
    normalized = []
    seen = set()
    for line in lines:
        grade = line.grading if group == "Z" else line.grading % 2
        item = Line(line.slope, grade, line.epsilon)
        if item not in seen:
            normalized.append(item)
            seen.add(item)
    return tuple(normalized)


def g(c: Line, d: Line, group: Group = "Z") -> int:
    """The KWZ grading function in the normalized universal-cover model.

    eta(s,g,epsilon) = angular_lift(s) + g, with angular_lift(0)=0.
    The exact floor difference is computed using cyclic order, not floats.
    """
    delta = d.grading - c.grading
    if slope_key(d.slope) < slope_key(c.slope):
        delta -= 1
    return delta if group == "Z" else delta % 2


def is_thin(C: Iterable[Line], D: Iterable[Line],
            group: Group = "Z") -> tuple[bool, int | None]:
    """Return (thin?, common grading n); n=None if no distinct-slope pair."""
    left, right = normalize(C, group), normalize(D, group)
    if not left or not right:
        raise ValueError("line sets must be non-empty")
    common: int | None = None
    for c in left:
        for d in right:
            if c.slope == d.slope:
                if c.epsilon == d.epsilon:
                    return False, None
            else:
                value = g(c, d, group)
                if common is None:
                    common = value
                elif value != common:
                    return False, None
    return True, common


def theta_contains(C: Iterable[Line], slope: str,
                   group: Group = "Z") -> bool:
    """Test whether slope belongs to Theta_G(C), directly from Definition 2.3."""
    candidate = Line(slope, 0, 0)  # standard rational test line (s,0,0)
    return is_thin((candidate,), C, group)[0]


def theta_on_candidates(C: Iterable[Line],
                        candidates: Iterable[str],
                        group: Group = "Z") -> dict[str, bool]:
    """Exact membership tests on a supplied finite candidate list.

    This does not enumerate every rational slope in Theta; it tests only the
    candidate slopes supplied by the caller.
    """
    lines = normalize(C, group)
    return {s: theta_contains(lines, s, group) for s in candidates}
