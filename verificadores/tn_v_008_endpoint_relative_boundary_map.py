#!/usr/bin/env python3
"""AH.7.848: exact endpoint-matching PL boundary homeomorphism for TN-V-008."""
from fractions import Fraction as F

RECT = (F(120), F(600), F(150), F(500))
CENTER = (F(360), F(325))

# Boundary vertices are listed counterclockwise, with corresponding target
# vertices after translating the After panel by 800 units to the left.
SOURCE = [
    (F(120), F(150)), (F(600), F(150)),
    (F(600), F(165)), (F(600), F(275)), (F(600), F(430)),
    (F(600), F(500)), (F(120), F(500)),
    (F(120), F(430)), (F(120), F(250)), (F(120), F(190)),
]
TARGET = [
    (F(120), F(150)), (F(600), F(150)),
    (F(600), F(155)), (F(600), F(370)), (F(600), F(470)),
    (F(600), F(500)), (F(120), F(500)),
    (F(120), F(430)), (F(120), F(370)), (F(120), F(190)),
]

ENDPOINTS = {
    "A-start": ((F(120), F(250)), (F(120), F(370))),
    "B-start": ((F(120), F(190)), (F(120), F(190))),
    "C-start": ((F(120), F(430)), (F(120), F(430))),
    "A-end": ((F(600), F(275)), (F(600), F(370))),
    "B-end": ((F(600), F(430)), (F(600), F(470))),
    "C-end": ((F(600), F(165)), (F(600), F(155))),
}

def det(a, b, c):
    return ((b[0]-a[0])*(c[1]-a[1])
            - (b[1]-a[1])*(c[0]-a[0]))

def main():
    assert len(SOURCE) == len(TARGET) == 10
    assert len(set(SOURCE)) == len(SOURCE)
    assert len(set(TARGET)) == len(TARGET)

    # Verify every endpoint correspondence is a boundary vertex pair.
    for label, (src, dst) in ENDPOINTS.items():
        assert src in SOURCE and dst in TARGET, label
        assert src[0] in (RECT[0], RECT[1])
        assert dst[0] == src[0]

    # Boundary order is preserved: all fan triangles around the common
    # interior point have strictly positive oriented area in both polygons.
    source_areas = [det(CENTER, SOURCE[i], SOURCE[(i+1) % len(SOURCE)])
                    for i in range(len(SOURCE))]
    target_areas = [det(CENTER, TARGET[i], TARGET[(i+1) % len(TARGET)])
                    for i in range(len(TARGET))]
    assert all(a > 0 for a in source_areas), source_areas
    assert all(a > 0 for a in target_areas), target_areas

    # The fan triangulations therefore define a continuous, orientation-
    # preserving PL homeomorphism of the rectangle, fixed at the four corners,
    # mapping each marked endpoint to its prescribed counterpart.
    print("AH.7.848 endpoint-relative PL boundary alignment: PASS")
    print("Marked endpoints matched: 6/6 (A, B, C at both boundary sides).")
    print("Boundary vertices: 10 source and 10 target; cyclic order preserved.")
    print("Fan triangles: 10 source and 10 target; all exact areas positive.")
    print("Four rectangle corners fixed; centre fixed at (360, 325).")
    print("An explicit piecewise-affine extension across the rectangle exists.")
    print("Scope: this aligns the boundary endpoint data only. It does not")
    print("interpolate the interior strands, certify collision-free motion,")
    print("or prove the required relative-boundary planar/ambient isotopy.")

if __name__ == "__main__":
    main()
