#!/usr/bin/env python3
"""AH.7.846: consolidate simultaneous determinant records by global algebraic time."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "verificadores" / "tn_v_008_event_classification.py"
spec = importlib.util.spec_from_file_location("ah837", SRC)
ah = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ah)

def same_root(a, ia, b, ib):
    common = sp.gcd(a, b)
    if common.degree() <= 0:
        return False
    for lo, hi, _ in ah.root_intervals(common, sp.Rational(1, 10**40)):
        if lo <= ia[1] and hi >= ia[0] and lo <= ib[1] and hi >= ib[0]:
            return True
    return False

def collect():
    states = ah.states()
    records = []
    for an, bn in (("A", "B"), ("A", "C"), ("B", "C")):
        a0, a1 = states["before"][an], states["after"][an]
        b0, b1 = states["before"][bn], states["after"][bn]
        for i in range(len(a0)-1):
            for j in range(len(b0)-1):
                polynomials = (
                    ah.poly(ah.orient(a0[i], a1[i], a0[i+1], a1[i+1], b0[j], b1[j])),
                    ah.poly(ah.orient(a0[i], a1[i], a0[i+1], a1[i+1], b0[j+1], b1[j+1])),
                    ah.poly(ah.orient(b0[j], b1[j], b0[j+1], b1[j+1], a0[i], a1[i])),
                    ah.poly(ah.orient(b0[j], b1[j], b0[j+1], b1[j+1], a0[i+1], a1[i+1])),
                )
                for k, poly in enumerate(polynomials):
                    if poly.is_zero:
                        continue
                    for lo, hi, mult in ah.root_intervals(poly, sp.Rational(1, 10**24)):
                        if hi <= 0 or lo >= 1:
                            continue
                        records.append({
                            "pair": an+bn, "segments": (i, j), "orientation": k,
                            "poly": poly, "interval": (lo, hi), "multiplicity": mult,
                        })
    return records

def consolidate(records):
    parent = list(range(len(records)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        x, y = find(x), find(y)
        if x != y:
            parent[y] = x
    for i in range(len(records)):
        for j in range(i+1, len(records)):
            if same_root(records[i]["poly"], records[i]["interval"],
                         records[j]["poly"], records[j]["interval"]):
                union(i, j)
    groups = {}
    for i, record in enumerate(records):
        groups.setdefault(find(i), []).append(record)
    return list(groups.values())

def main():
    records = collect()
    clusters = consolidate(records)
    multi = [g for g in clusters if len(g) > 1]
    assert len(records) == 214, len(records)
    assert len(clusters) == 108, len(clusters)
    assert len(multi) == 106, len(multi)
    assert max(map(len, clusters)) == 2

    cross_pair = [g for g in clusters
                  if len({r["pair"] for r in g}) > 1]
    same_pair = [g for g in clusters
                 if len({r["pair"] for r in g}) == 1]
    distinct_pair_counts = {}
    for group in clusters:
        count = len({r["pair"] for r in group})
        distinct_pair_counts[count] = distinct_pair_counts.get(count, 0) + 1

    print("AH.7.846 global simultaneous-event incidence ledger: PASS")
    print("Raw determinant records:", len(records))
    print("Distinct algebraic time clusters:", len(clusters))
    print("Clusters with multiple determinant records:", len(multi))
    print("Clusters involving multiple wire-pair types:", len(cross_pair))
    print("Clusters involving one wire-pair type:", len(same_pair))
    print("Distribution by distinct wire-pair types:", dict(sorted(distinct_pair_counts.items())))
    print("Maximum determinant records in a cluster:", max(map(len, clusters)))
    print("Interpretation: the ledger consolidates source records by algebraic time")
    print("and records which wire-pair types share that time.")
    print("A shared determinant-event time is not, by itself, proof of a geometric")
    print("multiway contact or crossing. Finite-segment incidence and event-list")
    print("exhaustivity remain separate obligations; no isotopy is certified.")

if __name__ == "__main__":
    main()
