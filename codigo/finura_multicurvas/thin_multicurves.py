"""Exact combinatorics for KWZ line sets and thin filling spaces.

Slopes are rational strings (for example "3/5") or "inf" for 1/0.
The universal-cover lift is normalized at slope 0 with grading 0.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable, Literal

Group = Literal["Z", "Z/2"]


def _canonical_slope(slope: str) -> str:
    if slope == "inf":
        return slope
    return str(Fraction(slope))


def slope_key(slope: str) -> tuple[int, Fraction]:
    """Counter-clockwise cyclic order on RP^1, starting at slope 0."""
    slope = _canonical_slope(slope)
    if slope == "inf":
        return (1, Fraction(0))
    value = Fraction(slope)
    if value >= 0:
        return (0, value)
    # Negative slopes occur after infinity; their numeric order is increasing.
    return (2, value)


@dataclass(frozen=True)
class Line:
    slope: str
    grading: int
    epsilon: int  # 0 = rational, 1 = special

    def __post_init__(self) -> None:
        if self.epsilon not in (0, 1):
            raise ValueError("epsilon must be 0 (rational) or 1 (special)")
        object.__setattr__(self, "slope", _canonical_slope(self.slope))


def normalize(lines: Iterable[Line], group: Group = "Z") -> tuple[Line, ...]:
    """Reduce gradings; remove duplicate projected lines for Z/2."""
    if group not in ("Z", "Z/2"):
        raise ValueError("group must be 'Z' or 'Z/2'")
    result, seen = [], set()
    for line in lines:
        grade = line.grading if group == "Z" else line.grading % 2
        item = Line(line.slope, grade, line.epsilon)
        if item not in seen:
            result.append(item)
            seen.add(item)
    return tuple(result)


def g(c: Line, d: Line, group: Group = "Z") -> int:
    """KWZ grading function via the floor of lifted angular difference."""
    delta = d.grading - c.grading
    if slope_key(d.slope) < slope_key(c.slope):
        delta -= 1
    return delta if group == "Z" else delta % 2


def is_thin(C: Iterable[Line], D: Iterable[Line],
            group: Group = "Z") -> tuple[bool, int | None]:
    """Definition 2.3; return thinness and common grading (if determined)."""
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
    """Membership in Theta_G(C), using the standard rational test line."""
    candidate = Line(slope, 0, 0)
    return is_thin((candidate,), C, group)[0]


def _oriented_vector(slope: str) -> tuple[int, int]:
    """Primitive integer vector with projective angle in [0, pi)."""
    slope = _canonical_slope(slope)
    if slope == "inf":
        return (0, 1)
    value = Fraction(slope)
    q, p = value.denominator, value.numerator
    return (q, p) if p >= 0 else (-q, -p)


def _gap_sample(start: str, end: str) -> str:
    """Find an exact rational slope strictly in the CCW open arc start->end."""
    a = _oriented_vector(start)
    b = _oriented_vector(end)
    # Lift the endpoint by one deck turn exactly when the arc crosses angle pi.
    if slope_key(end) < slope_key(start):
        b = (-b[0], -b[1])
    x, y = a[0] + b[0], a[1] + b[1]
    if x == 0:
        return "inf"
    return str(Fraction(y, x))


def theta_profile(C: Iterable[Line], group: Group = "Z") -> dict:
    """Describe all of Theta_G(C) by support-point and open-gap membership.

    For |S_C|=1, Lemma 2.6 is returned in closed form. For larger support,
    membership is constant on every open gap between consecutive support
    slopes; one exact rational sample determines each gap.
    """
    lines = normalize(C, group)
    if not lines:
        raise ValueError("C must be non-empty")
    support = sorted({line.slope for line in lines}, key=slope_key)

    if len(support) == 1:
        s = support[0]
        same_slope = [line for line in lines if line.slope == s]
        consistent = all(g(a, b, group) == 0
                         for a in same_slope for b in same_slope)
        special = all(line.epsilon == 1 for line in same_slope)
        if not consistent and special:
            kind = "single_point"
        elif consistent and special:
            kind = "all"
        elif not consistent and not special:
            kind = "empty"
        else:
            kind = "punctured_circle"
        return {"kind": kind, "support": support,
                "point_membership": {s: theta_contains(lines, s, group)},
                "gaps": []}

    points = {s: theta_contains(lines, s, group) for s in support}
    gaps = []
    for i, start in enumerate(support):
        end = support[(i + 1) % len(support)]
        sample = _gap_sample(start, end)
        gaps.append({"start": start, "end": end, "sample": sample,
                     "included": theta_contains(lines, sample, group)})

    # Count connected runs in the cyclic cell decomposition.
    cell_count = len(support) * 2
    included = []
    for i, start in enumerate(support):
        included.append(points[start])
        included.append(gaps[i]["included"])
    gap_values = [gap["included"] for gap in gaps]
    point_count = sum(points.values())
    if all(included):
        kind = "all"
    elif not any(gap_values):
        if point_count == 0:
            kind = "empty"
        elif point_count == 1:
            kind = "single_point"
        elif point_count == 2:
            kind = "two_points" if group == "Z" else "disconnected"
        else:
            kind = "disconnected"
    else:
        transitions = sum(included[i] and not included[(i + 1) % cell_count]
                          for i in range(cell_count))
        kind = "interval" if transitions <= 1 else "disconnected"
    return {"kind": kind, "support": support,
            "point_membership": points, "gaps": gaps}


def theta_on_candidates(C: Iterable[Line], candidates: Iterable[str],
                        group: Group = "Z") -> dict[str, bool]:
    """Exact membership tests on a finite caller-supplied candidate list."""
    lines = normalize(C, group)
    return {s: theta_contains(lines, s, group) for s in candidates}
