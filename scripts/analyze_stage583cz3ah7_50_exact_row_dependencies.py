#!/usr/bin/env python3
"""AH.7.50: exact rational dependencies among blocker-incidence rows."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from fractions import Fraction
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")

def load_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:
        raise ValueError("manifest checksum mismatch")
    data=json.loads(raw)
    if data.get("source_sha256")!=SOURCE_SHA or data.get("active_classes")!=list(ACTIVE):
        raise ValueError("manifest provenance or active partition mismatch")
    return data

def normalize(edges, universe=ACTIVE):
    allowed=set(universe); out=set()
    for edge in edges:
        item=frozenset(edge)
        if not item or not item<=allowed:
            raise ValueError("empty edge or label outside universe")
        out.add(item)
    if not out:
        raise ValueError("empty hypergraph")
    return tuple(sorted(out,key=lambda x:(len(x),tuple(sorted(x)))))

def blockers(edges, universe=ACTIVE):
    family=normalize(edges,universe); labels=tuple(universe); result=[]
    for size in range(1,len(labels)+1):
        for candidate in itertools.combinations(labels,size):
            c=set(candidate)
            if all(c.intersection(edge) for edge in family) and not any(set(old)<c for old in result):
                result.append(candidate)
    return tuple(sorted(result,key=lambda x:(len(x),tuple(sorted(x)))))

def primitive_integer(vector):
    from math import gcd, lcm
    denominator=1
    for value in vector:
        denominator=lcm(denominator,value.denominator)
    values=[int(value*denominator) for value in vector]
    divisor=0
    for value in values: divisor=gcd(divisor,abs(value))
    if divisor: values=[value//divisor for value in values]
    first=next((value for value in values if value),0)
    if first<0: values=[-value for value in values]
    return values

def exact_left_nullspace(matrix, ncols):
    """RREF of M^T over Q; return primitive integer row dependencies."""
    a=[[Fraction(matrix[i][j]) for i in range(len(matrix))] for j in range(ncols)]
    rows=len(a); cols=len(matrix)
    pivot_columns=[]; pivot_row=0
    for col in range(cols):
        pivot=next((r for r in range(pivot_row,rows) if a[r][col]),None)
        if pivot is None: continue
        a[pivot_row],a[pivot]=a[pivot],a[pivot_row]
        value=a[pivot_row][col]
        a[pivot_row]=[x/value for x in a[pivot_row]]
        for r in range(rows):
            if r==pivot_row or not a[r][col]: continue
            factor=a[r][col]
            a[r]=[x-factor*y for x,y in zip(a[r],a[pivot_row])]
        pivot_columns.append(col); pivot_row+=1
        if pivot_row==rows: break
    free_columns=[c for c in range(cols) if c not in pivot_columns]
    basis=[]
    for free in free_columns:
        vector=[Fraction(0) for _ in range(cols)]
        vector[free]=Fraction(1)
        for r,pivot_col in enumerate(pivot_columns):
            vector[pivot_col]=-a[r][free]
        basis.append(primitive_integer(vector))
    return pivot_row,basis

def analyze_family(edges, universe=ACTIVE):
    b=blockers(edges,universe)
    matrix=[[int(label in item) for item in b] for label in universe]
    rank,basis=exact_left_nullspace(matrix,len(b))
    checks=[]
    for vector in basis:
        residual=[sum(vector[i]*matrix[i][j] for i in range(len(universe))) for j in range(len(b))]
        checks.append(all(value==0 for value in residual))
    if not all(checks): raise AssertionError("a proposed dependency does not annihilate every blocker")
    support=[universe[i] for i,v in enumerate(basis[0]) if v] if basis else []
    return {
      "blocker_count":len(b),"matrix_shape":[len(universe),len(b)],
      "rank_over_Q":rank,"left_nullity":len(basis),
      "primitive_integer_basis":[{universe[i]:v for i,v in enumerate(vector) if v} for vector in basis],
      "basis_vectors_in_class_order":basis,
      "basis_supports":[[universe[i] for i,v in enumerate(vector) if v] for vector in basis],
      "every_blocker_annihilated":[bool(x) for x in checks],
      "row_sums":{label:sum(matrix[i]) for i,label in enumerate(universe)}
    }

def analyze(data):
    results={}
    for threshold in ("0.01","0.1"):
        left=data["thresholds"]["{1,4}"][threshold]
        right=data["thresholds"]["{2,3}"][threshold]
        union=sorted({tuple(x) for x in left+right})
        results[threshold]={
          "{1,4}":analyze_family(left),
          "{2,3}":analyze_family(right),
          "union":analyze_family(union)
        }
    return {
      "status":"validated","stage":"AH.7.50","source_sha256":SOURCE_SHA,
      "manifest_sha256":MANIFEST_SHA,"active_classes":list(ACTIVE),
      "method":"Exact Gaussian elimination over fractions.Fraction on the transpose of the binary incidence matrix. Each null vector is converted to a primitive integer vector and checked against every blocker column.",
      "results_by_threshold":results,
      "interpretation_limit":"The dependencies are exact linear relations among the labelled rows of these finite incidence matrices. They are not asserted to be topological invariants or causal relations."
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--manifest",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    result=analyze(load_manifest(args.manifest))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({t:{h:{"blockers":v["blocker_count"],"rank":v["rank_over_Q"],
      "nullity":v["left_nullity"],"basis":v["primitive_integer_basis"],
      "verified":all(v["every_blocker_annihilated"])} for h,v in fam.items()}
      for t,fam in result["results_by_threshold"].items()},sort_keys=True))
if __name__=="__main__": main()
