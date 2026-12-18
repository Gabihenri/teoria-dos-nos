"""Exact rational-coordinate verifier for an isolated Reidemeister II bigon.

The certificate checks two marked strands in a rectangular disk, unchanged
exterior data, no crossings before, exactly two proper crossings after,
consistent over-strand identity, and opposite oriented determinant signs.
It certifies this polygonal diagram pattern, not an explicit isotopy movie.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Point: TypeAlias = tuple[Q, Q]
Rect: TypeAlias = tuple[Q, Q, Q, Q]
Path: TypeAlias = tuple[Point, ...]


@dataclass(frozen=True)
class R2DiskCertificate:
    disk: Rect
    p_start: Point
    p_end: Point
    q_start: Point
    q_end: Point
    before_p: Path
    before_q: Path
    after_p: Path
    after_q: Path
    exterior_before: tuple[Path, ...]
    exterior_after: tuple[Path, ...]
    over_strand: str  # "P" or "Q"


def _cross(a: Point, b: Point, c: Point) -> Q:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _on_segment(a: Point, b: Point, p: Point) -> bool:
    return (_cross(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def _intersection_kind(a: Point, b: Point, c: Point, d: Point) -> str:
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
    rx, ry = b[0] - a[0], b[1] - a[1]
    sx, sy = d[0] - c[0], d[1] - c[1]
    den = rx * sy - ry * sx
    t = ((c[0] - a[0]) * sy - (c[1] - a[1]) * sx) / den
    return (a[0] + t * rx, a[1] + t * ry)


def _inside(p: Point, r: Rect) -> bool:
    xmin, ymin, xmax, ymax = r
    return xmin < p[0] < xmax and ymin < p[1] < ymax


def _boundary(p: Point, r: Rect) -> bool:
    xmin, ymin, xmax, ymax = r
    return (p[0] in (xmin, xmax) and ymin <= p[1] <= ymax) or (
        p[1] in (ymin, ymax) and xmin <= p[0] <= xmax
    )


def _clip_interval(a: Point, b: Point, r: Rect):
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


def _self_errors(path: Path, label: str) -> list[str]:
    errors = []
    if len(path) < 2:
        return [f"{label} path must contain at least one segment"]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        if a == b:
            errors.append(f"{label} has a zero-length segment")
        if i + 2 < len(path):
            nxt = path[i + 2]
            cross = _cross(a, b, nxt)
            dot = (b[0] - a[0]) * (nxt[0] - b[0]) + (b[1] - a[1]) * (nxt[1] - b[1])
            if cross == 0 and dot < 0:
                errors.append(f"{label} has an adjacent collinear backtrack")
                return errors
        for j in range(i + 2, len(path) - 1):
            kind = _intersection_kind(a, b, path[j], path[j + 1])
            if kind != "none":
                errors.append(f"{label} is not simple (self-intersection or contact)")
                return errors
    return errors


def _pair_intersections(p: Path, q: Path):
    hits = []
    for i, (a, b) in enumerate(zip(p, p[1:])):
        for j, (c, d) in enumerate(zip(q, q[1:])):
            kind = _intersection_kind(a, b, c, d)
            if kind == "proper":
                hits.append((i, j, _proper_intersection(a, b, c, d)))
            elif kind == "contact":
                return None
    return hits


def _det_sign(p: Path, i: int, q: Path, j: int, over: str) -> int:
    over_path, under_path = (p, q) if over == "P" else (q, p)
    oi, ui = (i, j) if over == "P" else (j, i)
    a, b = over_path[oi], over_path[oi + 1]
    c, d = under_path[ui], under_path[ui + 1]
    det = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
    return 1 if det > 0 else -1 if det < 0 else 0


def _twice_area(poly: tuple[Point, ...]) -> Q:
    return sum(poly[i][0] * poly[(i + 1) % len(poly)][1]
               - poly[(i + 1) % len(poly)][0] * poly[i][1]
               for i in range(len(poly)))


def r2_disk_certificate_errors(cert: R2DiskCertificate) -> list[str]:
    errors: list[str] = []
    xmin, ymin, xmax, ymax = cert.disk
    if not (xmin < xmax and ymin < ymax):
        return ["disk rectangle must have positive width and height"]
    if cert.over_strand not in {"P", "Q"}:
        errors.append("over_strand must be P or Q")

    ports = (cert.p_start, cert.p_end, cert.q_start, cert.q_end)
    if len(set(ports)) != 4:
        errors.append("R2 requires four distinct marked boundary attachments")
    if any(not _boundary(port, cert.disk) for port in ports):
        errors.append("all four attachments must lie on the disk boundary")

    path_sets = (
        ("before P", cert.before_p, cert.p_start, cert.p_end),
        ("before Q", cert.before_q, cert.q_start, cert.q_end),
        ("after P", cert.after_p, cert.p_start, cert.p_end),
        ("after Q", cert.after_q, cert.q_start, cert.q_end),
    )
    for label, path, start, end in path_sets:
        if len(path) < 2:
            errors.append(f"{label} path must contain at least one segment")
            continue
        if path[0] != start or path[-1] != end:
            errors.append(f"{label} endpoints do not match marked attachments")
        if any(not _inside(point, cert.disk) for point in path[1:-1]):
            errors.append(f"{label} has a non-attachment vertex outside the disk interior")
        errors.extend(_self_errors(path, label))

    if cert.exterior_before != cert.exterior_after:
        errors.append("exterior diagram data changed across the proposed move")
    for component in cert.exterior_before:
        if len(component) != 2:
            errors.append("each exterior attachment component must be one segment")
            continue
        a, b = component
        ports_here = [port for port in ports if port in component]
        if len(ports_here) != 1:
            errors.append("each exterior segment must meet exactly one marked port")
            continue
        port = ports_here[0]
        interval = _clip_interval(a, b, cert.disk)
        expected = (Q(1), Q(1)) if b == port else (Q(0), Q(0))
        if interval != expected:
            errors.append("exterior segment enters or touches the disk beyond its marked port")

    before_hits = _pair_intersections(cert.before_p, cert.before_q)
    after_hits = _pair_intersections(cert.after_p, cert.after_q)
    if before_hits is None:
        errors.append("before strands have a non-proper mutual contact")
    elif before_hits:
        errors.append("before strands must be disjoint")
    if after_hits is None:
        errors.append("after strands have a non-proper mutual contact")
    elif len(after_hits) != 2:
        errors.append(f"after strands must have exactly two proper crossings; got {len(after_hits)}")
    else:
        signs = []
        for i, j, point in after_hits:
            if not _inside(point, cert.disk):
                errors.append("each R2 crossing must lie strictly inside the disk")
            signs.append(_det_sign(cert.after_p, i, cert.after_q, j, cert.over_strand))
        if 0 in signs:
            errors.append("crossing determinant must be nonzero at both R2 crossings")
        elif signs[0] == signs[1]:
            errors.append("R2 crossings must have opposite oriented determinant signs")

        # The bigon boundary consists of the Q subarc between the two
        # crossing points and the corresponding P subarc.
        hits_sorted = sorted(after_hits, key=lambda item: item[0])
        (pi, qi, first), (pj, qj, second) = hits_sorted
        if pi == pj or qi == qj:
            errors.append("R2 bigon must use distinct segments on both strands")
        else:
            q_vertices = cert.after_q[qi + 1:qj + 1]
            p_vertices = cert.after_p[pi + 1:pj + 1]
            bigon = (first,) + q_vertices + (second,) + tuple(reversed(p_vertices))
            if len(bigon) < 3 or _twice_area(bigon) == 0:
                errors.append("R2 bigon must have nonzero signed area")
    return errors


def r2_disk_certificate_crossings(cert: R2DiskCertificate) -> tuple[Point, ...]:
    hits = _pair_intersections(cert.after_p, cert.after_q)
    if hits is None or len(hits) != 2:
        return ()
    return tuple(item[2] for item in sorted(hits, key=lambda item: item[0]))


def r2_crossing_determinant_signs(cert: R2DiskCertificate) -> tuple[int, ...]:
    hits = _pair_intersections(cert.after_p, cert.after_q)
    if hits is None or len(hits) != 2 or cert.over_strand not in {"P", "Q"}:
        return ()
    ordered = sorted(hits, key=lambda item: item[0])
    return tuple(_det_sign(cert.after_p, i, cert.after_q, j, cert.over_strand)
                 for i, j, _ in ordered)
