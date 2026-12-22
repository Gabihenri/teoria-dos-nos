"""Conservative exact verifier for rational spatial polygonal links.

A pair of non-adjacent segments is certified disjoint only when their
supporting lines are provably skew (nonzero scalar triple product). Coplanar
or parallel pairs are rejected as inconclusive, even when actually disjoint.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Point3: TypeAlias = tuple[Q, Q, Q]
Path3: TypeAlias = tuple[Point3, ...]


@dataclass(frozen=True)
class SpatialPolygonalLink:
    components: tuple[Path3, ...]
    closed: tuple[bool, ...]


@dataclass(frozen=True)
class SpatialEmbeddingAudit:
    errors: tuple[str, ...]
    certified_segment_pairs: int
    inconclusive_segment_pairs: int

    @property
    def certified_embedding(self) -> bool:
        return not self.errors and self.inconclusive_segment_pairs == 0


def _sub(a: Point3, b: Point3) -> Point3:
    return tuple(a[i] - b[i] for i in range(3))


def _cross(a: Point3, b: Point3) -> Point3:
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def _dot(a: Point3, b: Point3) -> Q:
    return sum(a[i]*b[i] for i in range(3))


def _triple(a: Point3, b: Point3, c: Point3) -> Q:
    return _dot(a, _cross(b, c))


def spatial_embedding_errors(link: SpatialPolygonalLink) -> SpatialEmbeddingAudit:
    errors: list[str] = []
    if len(link.components) != len(link.closed):
        return SpatialEmbeddingAudit(("closed flags must match component count",), 0, 0)
    segments: list[tuple[int, int, Point3, Point3]] = []
    for ci, path in enumerate(link.components):
        if len(path) < (3 if link.closed[ci] else 2):
            errors.append(f"component {ci}: too few vertices")
            continue
        if link.closed[ci] and path[0] != path[-1]:
            errors.append(f"component {ci}: closed path must repeat its first vertex")
        if not link.closed[ci] and path[0] == path[-1]:
            errors.append(f"component {ci}: open path has coincident endpoints")
        for vi, (a, b) in enumerate(zip(path, path[1:])):
            if a == b:
                errors.append(f"component {ci}: zero-length segment {vi}")
            segments.append((ci, vi, a, b))
        # Adjacent segments may meet at their common vertex, but may not
        # reverse along the same line or overlap.
        for vi in range(len(path)-2):
            u, v = _sub(path[vi+1], path[vi]), _sub(path[vi+2], path[vi+1])
            cross = _cross(u, v)
            if cross == (0, 0, 0) and _dot(u, v) < 0:
                errors.append(f"component {ci}: adjacent segments {vi}/{vi+1} backtrack")
    certified = inconclusive = 0
    for i, (ca, ia, a, b) in enumerate(segments):
        u = _sub(b, a)
        for cb, ib, c, d in segments[i+1:]:
            v = _sub(d, c)
            adjacent = ca == cb and (abs(ia-ib) == 1 or
                (link.closed[ca] and {ia, ib} == {0, len(link.components[ca])-2}))
            if adjacent:
                continue
            if a == c or a == d or b == c or b == d:
                errors.append(f"segments ({ca},{ia}) and ({cb},{ib}) share a forbidden vertex")
                continue
            if _triple(u, v, _sub(c, a)) != 0:
                certified += 1
            else:
                inconclusive += 1
                errors.append(
                    f"segments ({ca},{ia}) and ({cb},{ib}) are not certified disjoint: "
                    "supporting lines are coplanar or parallel"
                )
    return SpatialEmbeddingAudit(tuple(errors), certified, inconclusive)
