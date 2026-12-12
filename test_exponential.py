import math
import unittest

from exponential import exponential


class TestExponential(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(exponential(0), 1)

    def test_one(self):
        self.assertAlmostEqual(exponential(1), math.e)

    def test_positive_integer(self):
        self.assertAlmostEqual(exponential(2), math.e ** 2)
        self.assertAlmostEqual(exponential(10), math.exp(10))

    def test_negative(self):
        self.assertAlmostEqual(exponential(-1), 1 / math.e)
        self.assertAlmostEqual(exponential(-2), math.exp(-2))

    def test_float_input(self):
        self.assertAlmostEqual(exponential(0.5), math.sqrt(math.e))
        self.assertAlmostEqual(exponential(1.5), math.exp(1.5))

    def test_additivity_property(self):
        # e^(a + b) == e^a * e^b
        a, b = 1.3, 2.7
        self.assertAlmostEqual(
            exponential(a + b), exponential(a) * exponential(b)
        )

    def test_large_negative_underflows_to_zero(self):
        self.assertEqual(exponential(-1000), 0.0)

    def test_large_positive_overflows(self):
        with self.assertRaises(OverflowError):
            exponential(1000)

    def test_non_numeric_input(self):
        for bad in ["2", None, [1], {"x": 1}]:
            with self.assertRaises(TypeError, msg=bad):
                exponential(bad)


if __name__ == "__main__":
    unittest.main()
