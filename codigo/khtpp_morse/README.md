# kht++ Morse trace checker

A small independent Python checker for the input-word grammar used by
kht++. It reproduces the orientation vector at every horizontal cut and
the pairing of the four boundary endpoints.

## Scope

- Reads slices from top to bottom.
- x_i and y_i exchange the two adjacent strands; their distinction is the
  over/under choice, not the endpoint permutation.
- l_i inserts a lower cap with orientation pair (0,1).
- r_i inserts a lower cap with orientation pair (1,0).
- u_i joins/removes an adjacent pair at the upper cut and requires opposite
  orientations.
- Computes boundary endpoint components by gluing local slices.

This does not compute Khovanov invariants, isotopies, the distinguished
puncture, parametrizing arcs, or a mapping-class element. In particular,
it does not establish that the effective slope map is x -> 4 - 1/x.

## Run

    python -m unittest -v

## Source convention

The transition rules are checked against Tangle::Tangle in
cbz20/khtpp/sources/modules/Tangles.cpp and the official input manual:
https://cbz20.raspberryip.com/code/khtpp/docs/Input.html
