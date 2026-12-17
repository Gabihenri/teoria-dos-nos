#!/usr/bin/env python3
"""AH.7.361: Euler characteristic of genuine boundary gluing."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Surface:
    genus: int
    boundary_components: int

    def __post_init__(self):
        if self.genus < 0 or self.boundary_components < 1:
            raise ValueError("require genus >= 0 and at least one boundary component")

    @property
    def euler_characteristic(self):
        return 2 - 2*self.genus - self.boundary_components


def glue_along_boundary(first: Surface, second: Surface, paired_components: int = 1):
    """Glue k pairs of boundary circles, orientation-reversingly, with no other identifications."""
    k=paired_components
    if k < 1 or k > min(first.boundary_components,second.boundary_components):
        raise ValueError("invalid number of paired boundary components")
    chi=first.euler_characteristic+second.euler_characteristic
    # Each paired circle has Euler characteristic zero.
    boundary=first.boundary_components+second.boundary_components-2*k
    components=1 if k==1 else None
    # For k=1, connected sum along boundary is connected.
    if k==1:
        genus=(2-boundary-chi)//2
        assert 2-boundary-chi >= 0 and (2-boundary-chi)%2==0
        return {"euler_characteristic":chi,"boundary_components":boundary,
                "genus":genus,"connected":True}
    # Multiple boundary identifications can connect components or create cycles
    # depending on the pairing graph; genus is not inferred without that graph.
    return {"euler_characteristic":chi,"boundary_components":boundary,
            "genus_not_determined_without_component_pairing_graph":True,
            "connected":False}


def verify():
    rows=[]
    for g1 in range(5):
        for g2 in range(5):
            for b1 in range(1,5):
                for b2 in range(1,5):
                    s1,s2=Surface(g1,b1),Surface(g2,b2)
                    result=glue_along_boundary(s1,s2,1)
                    expected_genus=g1+g2
                    expected_boundary=b1+b2-2
                    assert result["genus"]==expected_genus
                    assert result["boundary_components"]==expected_boundary
                    assert result["euler_characteristic"]==s1.euler_characteristic+s2.euler_characteristic
                    rows.append((g1,g2,b1,b2))
    # AH.7.360 fixtures are closed maps with a central vertex and four
    # newly added edges; this is not gluing along a boundary circle.
    return {
        "one_boundary_pair_theorem":"g(glued)=g1+g2",
        "tested_parameter_combinations":len(rows),
        "boundary_formula":"b=b1+b2-2",
        "euler_formula":"chi=chi1+chi2",
        "ah7360_scope_correction":"The AH.7.360 construction is a valid comparison of closed ribbon maps, but it does not implement gluing of two surfaces along their entire induced boundary circles. Its differing genera therefore do not establish dependence under genuine boundary gluing."
    }


if __name__=="__main__":
    print(verify())
