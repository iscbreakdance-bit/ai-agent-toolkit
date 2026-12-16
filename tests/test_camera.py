import unittest
from agent_toolkit.camera import dolly_zoom

class CameraTests(unittest.TestCase):
    def test_constant_framing(self):
        rows = dolly_zoom(4, 8, 28, 49)
        self.assertEqual(len(rows), 49)
        self.assertEqual(rows[-1]["focal_mm"], 56)
        for row in rows:
            self.assertAlmostEqual(row["focal_mm"] / row["distance_m"], 7)

    def test_reverse(self):
        self.assertEqual(dolly_zoom(8, 4, 56, 2)[-1]["focal_mm"], 28)

    def test_invalid(self):
        for values in [(0, 8, 28), (4, float("nan"), 28), (4, 8, -2), (4, 8, 28, 1)]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                dolly_zoom(*values)
