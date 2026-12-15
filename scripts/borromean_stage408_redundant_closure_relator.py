#!/usr/bin/env python3
"""Stage 408: exact redundancy identity among closed-braid relators."""
# Re-run trigger: verify the boundary-word consequence in CI.
import importlib.util,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"scripts/borromean_stage404_magnus_ideal_degree4.py"
OUT=ROOT/"certificados/borromean_stage408_redundant_closure_relator.json"
spec=importlib.util.spec_from_file_location("stage404",SOURCE)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def encode(rows):
    return m.parse_rows(rows,{"x1":1,"x2":2,"x3":3})
def main():
    data=json.loads(m.BRAID.read_text())
    beta=data["automorphisms"]["beta"]
    images={i:encode(beta[f"x{i}"]) for i in (1,2,3)}
    L=(1,2,3)
    beta_L=m.substitute(L,images)
    rel={i:m.reduce_word(tuple([-i])+images[i]) for i in (1,2,3)}
    # beta(x_i)=x_i r_i. The preserved boundary word gives
    # r1 * x2*r2*x2^-1 * (x2*x3)*r3*(x2*x3)^-1 = 1.
    c1=rel[1]
    c2=m.reduce_word((2,)+rel[2]+(-2,))
    c3=m.reduce_word((2,3)+rel[3]+(-3,-2))
    product=m.reduce_word(c1+c2+c3)
    # Isolate the third conjugate: c3=(c1*c2)^-1.
    rhs=m.inverse_word(m.reduce_word(c1+c2))
    payload={
      "stage":408,
      "beta_preserves_boundary_word":beta_L==L,
      "boundary_word_image":list(beta_L),
      "relator_lengths":{str(i):len(rel[i]) for i in (1,2,3)},
      "identity_factors":{
        "c1":"r1",
        "c2":"x2*r2*x2^-1",
        "c3":"(x2*x3)*r3*(x2*x3)^-1"
      },
      "conjugated_relator_product_reduces_to_identity":product==(),
      "product_reduced_word":list(product),
      "third_conjugate_equals_inverse_of_first_two":c3==rhs,
      "third_conjugate_word":list(c3),
      "inverse_first_two_word":list(rhs),
      "consequence":"The normal closure of {r1,r2,r3} equals the normal closure of {r1,r2}; r3 is redundant in the closed-braid presentation. This is an exact free-group identity, not a bounded search.",
      "proof":"beta(x_i)=x_i*r_i. Since beta(x1*x2*x3)=x1*x2*x3, cancellation of x1 gives r1*x2*r2*x3*r3=x2*x3. Multiplying on the right by (x2*x3)^-1 yields r1*(x2*r2*x2^-1)*((x2*x3)*r3*(x2*x3)^-1)=1.",
      "limitations":[
        "This proves redundancy of one closure relator only.",
        "It does not identify the remaining two candidate relators with both semisimplicial relators.",
        "It does not establish the geometric peripheral identification of the braid-axis candidate with the original link pair."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__":main()
