"""Shared oriented crossing-sign convention.

For oriented tangent vectors v_over and v_under, the sign is
sgn(det(v_over, v_under)). Reversing exactly one strand or applying an
orientation-reversing planar map flips the sign; reversing both preserves it.
"""
from __future__ import annotations


def determinant_sign(
    over_start: tuple, over_end: tuple,
    under_start: tuple, under_end: tuple,
) -> int:
    """Return sign(det(v_over, v_under)) using exact input arithmetic."""
    vx = over_end[0] - over_start[0]
    vy = over_end[1] - over_start[1]
    wx = under_end[0] - under_start[0]
    wy = under_end[1] - under_start[1]
    det = vx * wy - vy * wx
    return 1 if det > 0 else -1 if det < 0 else 0
