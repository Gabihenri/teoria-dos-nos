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
    if "/" in slope:
        numerator, denominator = slope.split("/", 1)
        denominator_value = int(denominator)
        if denominator_value == 0:
            raise ValueError("finite slope denominator must be non-zero")
        return str(Fraction(int(numerator), denominator_value))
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


def is_s_rational(C: Iterable[Line], slope: str) -> bool:
    """A line set is s-rational when every line over s is rational."""
    target = _canonical_slope(slope)
    return all(line.epsilon == 0 for line in C if line.slope == target)


def is_trivial(C: Iterable[Line], group: Group = "Z") -> bool:
    """KWZ triviality: all lines special and supported at one slope."""
    lines = normalize(C, group)
    if not lines:
        raise ValueError("line set must be non-empty")
    support = {line.slope for line in lines}
    return len(support) == 1 and all(line.epsilon == 1 for line in lines)


def is_exceptional(C: Iterable[Line], group: Group = "Z") -> bool:
    """Definition 2.12; no exceptional line sets exist over Z/2."""
    lines = normalize(C, group)
    if not lines:
        raise ValueError("line set must be non-empty")
    if group == "Z/2":
        return False
    support = sorted({line.slope for line in lines}, key=slope_key)
    if len(support) != 2:
        return False
    first = [line for line in lines if line.slope == support[0]]
    second = [line for line in lines if line.slope == support[1]]
    for fiber in (first, second):
        if any(g(x, y, group) != 0 for x in fiber for y in fiber):
            return False
    return any(g(x, y, group) != 0 and g(y, x, group) != 0
               for x in first for y in second)


def theta_boundary(C: Iterable[Line], group: Group = "Z") -> set[str]:
    """Topological boundary of Theta_G(C) in RP^1."""
    profile = theta_profile(C, group)
    if len(profile["support"]) == 1:
        if profile["kind"] in ("single_point", "punctured_circle"):
            return set(profile["support"])
        return set()
    boundary = set()
    points = profile["point_membership"]
    gaps = profile["gaps"]
    for i, slope in enumerate(profile["support"]):
        left_gap = gaps[i - 1]["included"]
        right_gap = gaps[i]["included"]
        point = points[slope]
        if point != left_gap or point != right_gap:
            boundary.add(slope)
    return boundary


def _theta_union_covers(C: tuple[Line, ...], D: tuple[Line, ...],
                        group: Group) -> tuple[bool, list[dict]]:
    """Exact finite cover test on the common support cell decomposition."""
    support = sorted({line.slope for line in C} | {line.slope for line in D},
                     key=slope_key)
    cells = []
    for slope in support:
        in_c, in_d = theta_contains(C, slope, group), theta_contains(D, slope, group)
        cells.append({"kind": "point", "slope": slope,
                      "in_C": in_c, "in_D": in_d,
                      "covered": in_c or in_d})
    if len(support) == 1:
        sample = "1" if support[0] == "0" else "0"
        in_c, in_d = theta_contains(C, sample, group), theta_contains(D, sample, group)
        cells.append({"kind": "complement_of_point", "excluded": support[0],
                      "sample": sample, "in_C": in_c, "in_D": in_d,
                      "covered": in_c or in_d})
    else:
        for i, start in enumerate(support):
            end = support[(i + 1) % len(support)]
            sample = _gap_sample(start, end)
            in_c, in_d = theta_contains(C, sample, group), theta_contains(D, sample, group)
            cells.append({"kind": "open_gap", "start": start, "end": end,
                          "sample": sample, "in_C": in_c, "in_D": in_d,
                          "covered": in_c or in_d})
    return all(cell["covered"] for cell in cells), cells


def thin_gluing_certificate(C: Iterable[Line], D: Iterable[Line],
                            group: Group = "Z") -> dict:
    """Audit thinness using Theorem 2.14 and cross-check Definition 2.3.

    If the theorem's hypotheses fail (trivial input or both exceptional),
    the direct pairwise definition remains the decision procedure.
    """
    left, right = normalize(C, group), normalize(D, group)
    if not left or not right:
        raise ValueError("line sets must be non-empty")
    direct_thin, direct_grade = is_thin(left, right, group)
    exceptional_left = is_exceptional(left, group)
    exceptional_right = is_exceptional(right, group)
    nontrivial = not is_trivial(left, group) and not is_trivial(right, group)
    theorem_applicable = nontrivial and not (exceptional_left and exceptional_right)

    result = {
        "thin": direct_thin,
        "direct_common_grading": direct_grade,
        "theorem_applicable": theorem_applicable,
        "exceptional": {"C": exceptional_left, "D": exceptional_right},
        "trivial": {"C": is_trivial(left, group), "D": is_trivial(right, group)},
    }
    if not theorem_applicable:
        result["method"] = "direct_definition"
        result["theorem_prediction"] = None
        return result

    covered, cells = _theta_union_covers(left, right, group)
    common_boundary = sorted(theta_boundary(left, group) &
                             theta_boundary(right, group), key=slope_key)
    boundary_checks = {
        slope: (is_s_rational(left, slope) or is_s_rational(right, slope))
        for slope in common_boundary
    }
    prediction = covered and all(boundary_checks.values())
    result.update({
        "method": "theorem_2_14",
        "theta_union_covers": covered,
        "coverage_cells": cells,
        "common_boundary": common_boundary,
        "boundary_checks": boundary_checks,
        "theorem_prediction": prediction,
        "cross_check": prediction == direct_thin,
    })
    return result
