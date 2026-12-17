#!/usr/bin/env python3
"""Exact finite audit of Landvoy's Alexander-trivial pretzel family.

This is a computational cross-check for selected odd c values. The universal
nontriviality theorem remains Landvoy (1998), Proposition 5.1.
"""
from __future__ import annotations

import sys
from pathlib import Path

# Support both `python scripts/file.py` and package-style unittest imports.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.verify_pretzel_kauffman_bracket import (
    normalized_jones_t,
    pretzel_bracket,
    writhe_pretzel,
)


def family_member(c: int) -> tuple[int, int, int]:
    if c >= -1 or c % 2 == 0:
        raise ValueError("c must be an odd integer strictly less than -1")
    return (c, -2 * c - 1, -2 * c + 1)


def family_jones(c: int) -> dict[int, int]:
    entries = family_member(c)
    orientation = (1, -1, -1)
    writhe = writhe_pretzel(entries, orientation)
    expected_writhe = 3 * c
    if writhe != expected_writhe:
        raise AssertionError((c, writhe, expected_writhe))
    return normalized_jones_t(pretzel_bracket(entries), writhe)


def family_summary(c: int) -> dict[str, int | bool | tuple[int, int, int]]:
    polynomial = family_jones(c)
    return {
        "c": c,
        "pretzel": family_member(c),
        "nontrivial_jones": polynomial != {0: 1},
        "min_degree": min(polynomial),
        "max_degree": max(polynomial),
        "span": max(polynomial) - min(polynomial),
        "nonzero_terms": len(polynomial),
    }


def main() -> None:
    for c in (-3, -5, -7, -9, -11):
        summary = family_summary(c)
        assert summary["nontrivial_jones"]
        assert summary["span"] == -4 * c - 1
        print(summary)


if __name__ == "__main__":
    main()

# CI trigger: family audit files and workflow are committed.
