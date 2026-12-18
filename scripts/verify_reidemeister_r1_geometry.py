"""Exact rational-coordinate certificate for an isolated polygonal R1 curl.

The checker verifies a two-attachment rectangular disk, fixed exterior
polyline data, one and only one proper self-crossing in the after-patch,
and a simple monogon loop. It is a geometric diagram certificate, not an
explicit ambient-isotopy movie or a proof about arbitrary diagrams.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Point: TypeAlias = tuple[Q, Q]
Rect: TypeAlias = tuple[Q, Q, Q, Q]


@dataclass(frozen=True)
class R1DiskCertificate:
    disk: Rect  # xmin, ymin, xmax, ymax
    incoming: Point
    outgoing: Point
    before_path: tuple[Point, ...]
    after_path: tuple[Point, ...]
    exterior_before: tuple[tuple[Point, ...], ...]
    exterior_after: tuple[tuple[Point, ...], ...]
    over_segment_index: int


def _cross(a: Point, b: Point, c: Point) -> Q:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _on_segment(a: Point, b: Point, p: Point) -> bool:
    return (_cross(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def _intersection_kind(a: Point, b: Point, c: Point, d: Point) -> str:
    """Return none, proper, or contact for two closed segments."""
    o1, o2 = _cross(a, b, c), _cross(a, b, d)
    o3, o4 = _cross(c, d, a), _cross(c, d, b)
    if o1 * o2 < 0 and o3 * o4 < 0:
        return "proper"
    if ((o1 == 0 and _on_segment(a, b, c))
        or (o2 == 0 and _on_segment(a, b, d))
        or (o3 == 0 and _on_segment(c, d, a))
        or (o4 == 0 and _on_segment(c, d, b))):
        return "contact"
    return "none"


def _proper_intersection(a: Point, b: Point, c: Point, d: Point) -> Point:
    # Exact line intersection using rational arithmetic.
    rx, ry = b[0] - a[0], b[1] - a[1]
    sx, sy = d[0] - c[0], d[1] - c[1]
    den = rx * sy - ry * sx
    t = ((c[0] - a[0]) * sy - (c[1] - a[1]) * sx) / den
    return (a[0] + t * rx, a[1] + t * ry)


def _self_intersections(path: tuple[Point, ...]):
    found = []
    for i in range(len(path) - 1):
        if path[i] == path[i + 1]:
            return None
        if i + 2 < len(path) and _cross(path[i], path[i + 1], path[i + 2]) == 0:
            if (_on_segment(path[i], path[i + 1], path[i + 2])
                or _on_segment(path[i + 1], path[i + 2], path[i])):
                return None
        for j in range(i + 2, len(path) - 1):
            kind = _intersection_kind(path[i], path[i + 1], path[j], path[j + 1])
            if kind == "proper":
                found.append((i, j, _proper_intersection(
                    path[i], path[i + 1], path[j], path[j + 1]
                )))
            elif kind == "contact":
                return None
    return found


def _inside_or_boundary(p: Point, r: Rect) -> bool:
    xmin, ymin, xmax, ymax = r
    return xmin <= p[0] <= xmax and ymin <= p[1] <= ymax


def _strictly_inside(p: Point, r: Rect) -> bool:
    xmin, ymin, xmax, ymax = r
    return xmin < p[0] < xmax and ymin < p[1] < ymax


def _on_boundary(p: Point, r: Rect) -> bool:
    xmin, ymin, xmax, ymax = r
    return (p[0] in (xmin, xmax) and ymin <= p[1] <= ymax) or (
        p[1] in (ymin, ymax) and xmin <= p[0] <= xmax
    )



def _segment_rectangle_interval(a: Point, b: Point, r: Rect):
    # Exact Liang-Barsky clipping; returns the parameter interval in [0,1].
    xmin, ymin, xmax, ymax = r
    lo, hi = Q(0), Q(1)
    for p, q in ((-(b[0] - a[0]), a[0] - xmin),
                 (b[0] - a[0], xmax - a[0]),
                 (-(b[1] - a[1]), a[1] - ymin),
                 (b[1] - a[1], ymax - a[1])):
        if p == 0:
            if q < 0:
                return None
            continue
        t = q / p
        if p < 0:
            lo = max(lo, t)
        else:
            hi = min(hi, t)
        if lo > hi:
            return None
    return (lo, hi) if lo <= hi else None


def _twice_signed_area(poly: tuple[Point, ...]) -> Q:
    return sum(
        poly[i][0] * poly[(i + 1) % len(poly)][1]
        - poly[(i + 1) % len(poly)][0] * poly[i][1]
        for i in range(len(poly))
    )


def r1_disk_certificate_errors(cert: R1DiskCertificate) -> list[str]:
    errors: list[str] = []
    xmin, ymin, xmax, ymax = cert.disk
    if not (xmin < xmax and ymin < ymax):
        return ["disk rectangle must have positive width and height"]

    if len(cert.before_path) < 2 or len(cert.after_path) < 4:
        return ["before/after paths have too few vertices"]
    for label, path in (("before", cert.before_path), ("after", cert.after_path)):
        if path[0] != cert.incoming or path[-1] != cert.outgoing:
            errors.append(f"{label}: path endpoints do not match marked attachments")
        if not _on_boundary(path[0], cert.disk) or not _on_boundary(path[-1], cert.disk):
            errors.append(f"{label}: attachments must lie on disk boundary")
        if any(not _strictly_inside(p, cert.disk) for p in path[1:-1]):
            errors.append(f"{label}: all non-attachment vertices must lie strictly inside disk")

    if cert.exterior_before != cert.exterior_after:
        errors.append("exterior diagram data changed across the proposed move")
    for component in cert.exterior_before:
        if len(component) < 2:
            errors.append("exterior components must contain at least one segment")
            continue
        for k, (p, q) in enumerate(zip(component, component[1:])):
            if _strictly_inside(p, cert.disk) or _strictly_inside(q, cert.disk):
                errors.append("exterior vertex enters the interior of the move disk")
                break
            # A segment incident to a marked port must leave the convex disk
            # immediately; an unrelated segment must not touch the disk.
            if p in (cert.incoming, cert.outgoing) or q in (cert.incoming, cert.outgoing):
                port = p if p in (cert.incoming, cert.outgoing) else q
                other = q if port == p else p
                interval = _segment_rectangle_interval(p, q, cert.disk)
                expected = (Q(1), Q(1)) if q == port else (Q(0), Q(0))
                if interval != expected:
                    errors.append("exterior segment enters the move disk beyond its marked port")
                    break
            elif (_inside_or_boundary(p, cert.disk) or _inside_or_boundary(q, cert.disk)
                  or _segment_rectangle_interval(p, q, cert.disk) is not None):
                errors.append("exterior segment intersects the move disk away from marked ports")
                break

    before_hits = _self_intersections(cert.before_path)
    after_hits = _self_intersections(cert.after_path)
    if before_hits is None:
        errors.append("before path has a degenerate segment or non-proper self-contact")
    elif before_hits:
        errors.append("before path is not simple")
    if after_hits is None:
        errors.append("after path has a degenerate segment or non-proper self-contact")
    elif len(after_hits) != 1:
        errors.append(f"after path must have exactly one proper self-crossing; got {len(after_hits)}")
    else:
        i, j, q = after_hits[0]
        if j < i + 2:
            errors.append("crossing segments are not distinct branches")
        if cert.over_segment_index not in (i, j):
            errors.append("over segment index must identify one of the crossing branches")
        if not _strictly_inside(q, cert.disk):
            errors.append("unique crossing must lie strictly inside the move disk")
        # The closed loop follows the first branch forward, intervening edges,
        # and the second branch backward to the crossing.
        loop = (q,) + cert.after_path[i + 1:j + 1] + (q,)
        if _twice_signed_area(loop[:-1]) == 0:
            errors.append("R1 monogon loop has zero signed area")
    return errors


def r1_disk_certificate_intersection(cert: R1DiskCertificate) -> Point | None:
    hits = _self_intersections(cert.after_path)
    return hits[0][2] if hits and len(hits) == 1 else None


def r1_crossing_determinant_sign(cert: R1DiskCertificate) -> int | None:
    hits = _self_intersections(cert.after_path)
    if not hits or len(hits) != 1:
        return None
    i, j, _ = hits[0]
    over, under = (i, j) if cert.over_segment_index == i else (j, i)
    a, b = cert.after_path[over], cert.after_path[over + 1]
    c, d = cert.after_path[under], cert.after_path[under + 1]
    det = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
    return 1 if det > 0 else -1 if det < 0 else 0
