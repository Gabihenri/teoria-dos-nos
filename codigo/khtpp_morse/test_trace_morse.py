import unittest
from trace_morse import trace_morse

T41_WORD = "r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0"
TB_WORD = (
    "l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2."
    "x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2"
)

class TestMorseTrace(unittest.TestCase):
    def test_figure_eight_tangle_cut_trace(self):
        result = trace_morse(T41_WORD, (1, 0))
        self.assertEqual(result.widths,
            (2, 4, 4, 4, 6, 6, 6, 6, 6, 6, 4, 4, 4, 2))
        self.assertEqual(result.bottom_orientation, (0, 1))
        self.assertEqual(result.boundary_components,
            (("bottom0", "bottom1"), ("top0", "top1")))

    def test_Tb_cut_trace(self):
        result = trace_morse(TB_WORD, (1, 1))
        self.assertEqual(result.widths,
            (2, 4, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 4,
             6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 4, 2))
        self.assertEqual(result.bottom_orientation, (1, 1))
        self.assertEqual(result.boundary_components,
            (("bottom0", "top0"), ("bottom1", "top1")))

    def test_cup_requires_opposite_orientations(self):
        with self.assertRaisesRegex(ValueError, "incompatible orientations"):
            trace_morse("u0", (1, 1))

    def test_crossing_index_is_checked(self):
        with self.assertRaisesRegex(ValueError, "exceeds cut width"):
            trace_morse("x1", (1,))

if __name__ == "__main__":
    unittest.main()
