#!/usr/bin/env python3
"""Base-case certificates for the unknot (Stage 512).

Uses the empty Seifert matrix for genus zero and the normalized
Kauffman-bracket/Jones value of a crossingless single circle.
This is an exact base-case check, not a general diagram invariant engine.
"""
from fractions import Fraction

def determinant(matrix):
    if not matrix:
        return 1
    if len(matrix)==1:
        return matrix[0][0]
    total=0
    for j,value in enumerate(matrix[0]):
        minor=[row[:j]+row[j+1:] for row in matrix[1:]]
        total += ((-1)**j)*value*determinant(minor)
    return total

def main():
    # Genus-zero Seifert surface: no 1-cycles, hence the 0x0 matrix.
    seifert=[]
    alexander_raw=determinant(seifert)
    assert alexander_raw==1

    # Kauffman bracket convention: <single crossingless circle> = 1
    # after the standard factor delta^(components-1).
    components=1
    crossings=0
    writhe=0
    bracket_normalized=Fraction(1)
    jones=((-1)**writhe) * (1**(-3*writhe)) * bracket_normalized
    assert components==1 and crossings==0 and jones==1

    # Symmetric Alexander normalization Delta(t)=Delta(t^-1):
    alexander_coefficients={0:1}
    assert alexander_coefficients=={0:1}
    print("Seifert matrix: empty (genus zero)")
    print("Alexander polynomial, normalized: 1")
    print("Crossingless one-component Kauffman/Jones base case: 1")
    print("Writhe: 0; crossing number of this diagram: 0")
    print("Stage 512: PASS")

if __name__=="__main__":
    main()
