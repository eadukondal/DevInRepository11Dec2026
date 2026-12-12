import unittest

from division import divide, floor_divide


class TestDivide(unittest.TestCase):
    def test_exact_division(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(9, 3), 3)

    def test_fractional_result(self):
        self.assertEqual(divide(10, 4), 2.5)
        self.assertAlmostEqual(divide(1, 3), 0.3333333333333333)

    def test_negative_operands(self):
        self.assertEqual(divide(-10, 2), -5)
        self.assertEqual(divide(10, -2), -5)
        self.assertEqual(divide(-10, -2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)
        with self.assertRaises(ZeroDivisionError):
            divide(0, 0)


class TestFloorDivide(unittest.TestCase):
    def test_floor_division(self):
        self.assertEqual(floor_divide(10, 4), 2)
        self.assertEqual(floor_divide(7, 2), 3)
        self.assertEqual(floor_divide(9, 3), 3)

    def test_floor_division_negative(self):
        # Python // rounds toward negative infinity
        self.assertEqual(floor_divide(-7, 2), -4)
        self.assertEqual(floor_divide(7, -2), -4)

    def test_floor_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            floor_divide(1, 0)


if __name__ == "__main__":
    unittest.main()
