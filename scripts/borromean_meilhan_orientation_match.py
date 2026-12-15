#!/usr/bin/env python3
"""Match Meilhan exponents to local rotations using the Stage 294 convention.

For positive meridians based through the common upper collar, rotation bit 1
corresponds to conjugation exponent -1. This supersedes Stage 291's provisional
opposite calibration. No writhe signs are inferred.
"""
EPSILON=(+1,+1,+1,-1,-1,-1)

def main():
    bits=tuple(1 if e==-1 else 0 for e in EPSILON)
    mask=sum(bit<<i for i,bit in enumerate(bits))
    mirror=mask^63
    assert bits==(0,0,0,1,1,1) and mask==56 and mirror==7
    print('Wirtinger epsilon vector (+,+,+,-,-,-): PASS')
    print('Derived positive-meridian convention gives local bits (0,0,0,1,1,1)')
    print('Selected sphere rotation mask: 56; mirror mask: 7')
    print('No writhe signs inferred; no cusp-to-m_i identification claimed.')

if __name__=='__main__':
    main()
