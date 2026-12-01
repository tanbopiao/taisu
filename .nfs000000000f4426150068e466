# -*- coding: utf-8 -*-
"""taisu 单元测试：配比、纯度、混合守恒、指纹与篡改现形。"""

import unittest
from fractions import Fraction

from taisu import TamperError, Taisu

ALLOY = {"gold": 6, "silver": 3, "copper": 1}  # 6:3:1


class TestTaisu(unittest.TestCase):
    def test_normalized_exact(self):
        t = Taisu(ALLOY)
        norm = t.normalized()
        self.assertEqual(norm["gold"], Fraction(3, 5))
        self.assertEqual(norm["silver"], Fraction(3, 10))
        self.assertEqual(norm["copper"], Fraction(1, 10))

    def test_normalized_sums_to_one(self):
        self.assertEqual(sum(Taisu(ALLOY).normalized().values()), Fraction(1))

    def test_purity(self):
        self.assertEqual(Taisu(ALLOY).purity(), Fraction(3, 5))
        self.assertEqual(Taisu({"a": 1, "b": 1}).purity(), Fraction(1, 2))

    def test_share(self):
        self.assertEqual(Taisu(ALLOY).share("copper"), Fraction(1, 10))

    def test_blend_conserves_total(self):
        a = Taisu({"x": 2, "y": 3})
        b = Taisu({"y": 1, "z": 4})
        c = a.blend(b, 2)
        self.assertEqual(sum(c.parts().values()), 2 * 5 + 1 * 5)
        self.assertEqual(c.parts()["x"], 2)
        self.assertEqual(c.parts()["y"], 3 + 2)
        self.assertEqual(c.parts()["z"], 8)

    def test_blend_ratio_fraction(self):
        a = Taisu({"x": 1})
        b = Taisu({"y": 1})
        c = a.blend(b, Fraction(1, 3))
        self.assertEqual(c.share("x"), Fraction(3, 4))
        self.assertEqual(c.share("y"), Fraction(1, 4))

    def test_fingerprint_scale_invariant(self):
        self.assertEqual(Taisu({"a": 1, "b": 3}).fingerprint(),
                         Taisu({"a": 25, "b": 75}).fingerprint())

    def test_fingerprint_order_invariant(self):
        self.assertEqual(Taisu(ALLOY).fingerprint(),
                         Taisu({"copper": 1, "gold": 6, "silver": 3}).fingerprint())

    def test_fingerprint_changes_on_tamper(self):
        fp = Taisu(ALLOY).fingerprint()
        tampered = Taisu({"gold": 6, "silver": 2, "copper": 1})
        self.assertFalse(tampered.verify(fp))

    def test_verify_ok(self):
        t = Taisu(ALLOY)
        _, fp = t.seal()
        self.assertTrue(t.verify(fp))

    def test_verify_substance_raises_on_tamper(self):
        t = Taisu(ALLOY)
        _, fp = t.seal()
        with self.assertRaises(TamperError):
            Taisu({"gold": 5, "silver": 3, "copper": 1}).verify_substance(fp)

    def test_invalid_inputs(self):
        for bad in ({}, {"a": 0}, {"a": -1}, {"": 1}):
            with self.assertRaises(ValueError):
                Taisu(bad)
        with self.assertRaises(ValueError):
            Taisu({"a": 1}).blend(Taisu({"b": 1}), -1)


if __name__ == "__main__":
    unittest.main()
