#!/usr/bin/env python3
"""Stage 405: explicit integral-lattice witness for the Stage 404 discrepancy."""
import json
from pathlib import Path
from sympy import Matrix, Rational
from sympy.matrices.normalforms import hermite_normal_form

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"certificados/borromean_stage404_magnus_ideal_degree4.json"
OUT=ROOT/"certificados/borromean_stage405_degree4_lattice_witness.json"

def vecstr(v):
    return [str(x) for x in v]

def main():
    data=json.loads(SRC.read_text())
    S=Matrix(data["semisimplicial_hnf"])
    C=Matrix(data["candidate_hnf"])
    if S.rank()!=S.cols or C.rank()!=C.cols:
        raise ValueError("HNF columns must be linearly independent for unique coordinates")

    def search(target, source, direction):
        for j in range(target.cols):
            v=target[:,j]
            try:
                q=source.gauss_jordan_solve(v)[0]
                q=[Rational(z) for z in q]
                if any(z.q!=1 for z in q):
                    return {
                      "direction":direction,
                      "target_column_zero_based":j,
                      "target_vector":vecstr(v),
                      "coordinates_in_source_rational_span":vecstr(q),
                      "coordinate_denominators":[int(z.q) for z in q],
                      "reason":"Unique rational coordinates exist but are not all integers; hence this vector is not in the source integral column lattice."
                    }
            except ValueError:
                # Find an exact integral left-annihilator separating v from source rational span.
                null=(source.T).nullspace()
                for y in null:
                    value=(y.T*v)[0]
                    if value:
                        from functools import reduce
                        from math import lcm, gcd
                        den=1
                        for z in y: den=lcm(den,int(z.q))
                        yi=[int(z*den) for z in y]
                        g=0
                        for z in yi: g=gcd(g,abs(z))
                        yi=[z//g for z in yi]
                        val=sum(yi[k]*int(v[k]) for k in range(len(yi)))
                        return {
                          "direction":direction,
                          "target_column_zero_based":j,
                          "target_vector":vecstr(v),
                          "integral_left_annihilator":yi,
                          "annihilator_on_source_columns":[0]*source.cols,
                          "annihilator_on_target_vector":val,
                          "reason":"An integral linear functional annihilates every source column but is nonzero on this target vector."
                        }
        return None

    witness=search(C,S,"candidate_not_in_semisimplicial") or search(S,C,"semisimplicial_not_in_candidate")
    if witness is None:
        raise SystemExit("No explicit non-membership witness found despite HNF inequality.")
    payload={
      "stage":405,
      "source_certificate":"certificados/borromean_stage404_magnus_ideal_degree4.json",
      "ambient_dimension":S.rows,
      "semisimplicial_lattice_rank":S.cols,
      "candidate_lattice_rank":C.cols,
      "explicit_witness":witness,
      "same_rational_column_space":S.rank()==C.rank() and S.row_join(C).rank()==S.rank(),
      "interpretation":"This is an exact certificate that the two integral truncated Magnus ideal lattices differ under the fixed provisional marking. It is not a certificate invariant under arbitrary changes of free basis and does not establish a difference of class-four nilpotent group quotients.",
      "limitations":[
        "The free-group marking remains provisional.",
        "No search over all Nielsen transformations or GL(3,Z) basis changes is performed.",
        "The truncated augmentation-algebra quotient is not identified here with the class-four nilpotent group quotient."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__": main()
