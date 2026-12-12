import math
import unittest

from calculator import (
    add, evaluate, modulo, multiply, power, subtract,
)
from division import divide
from exponential import exponential


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(3, 7), 21)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)

    def test_modulo(self):
        self.assertEqual(modulo(10, 3), 1)
        with self.assertRaises(ZeroDivisionError):
            modulo(1, 0)

    def test_exponential(self):
        self.assertEqual(exponential(0), 1)
        self.assertAlmostEqual(exponential(1), math.e)
        self.assertAlmostEqual(exponential(-1), 1 / math.e)


class TestEvaluate(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(evaluate("2 + 3"), 5)
        self.assertEqual(evaluate("10 - 4"), 6)
        self.assertEqual(evaluate("3 * 7"), 21)
        self.assertEqual(evaluate("10 / 4"), 2.5)
        self.assertEqual(evaluate("10 // 4"), 2)
        self.assertEqual(evaluate("10 % 3"), 1)
        self.assertEqual(evaluate("2 ** 10"), 1024)

    def test_precedence_and_parentheses(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)
        self.assertEqual(evaluate("2 * (3 + 4) / 7"), 2)

    def test_unary_operators(self):
        self.assertEqual(evaluate("-5"), -5)
        self.assertEqual(evaluate("--5"), 5)
        self.assertEqual(evaluate("-(3 + 2)"), -5)

    def test_float_and_scientific_literals(self):
        self.assertEqual(evaluate("2.5 * 2"), 5)
        self.assertAlmostEqual(evaluate("0.1 + 0.2"), 0.3)
        self.assertEqual(evaluate("1e3"), 1000)
        self.assertEqual(evaluate("1.5e-2"), 0.015)

    def test_power_edge_cases(self):
        self.assertEqual(evaluate("2 ** -1"), 0.5)
        self.assertEqual(evaluate("-2 ** 2"), -4)
        self.assertEqual(evaluate("(-2) ** 2"), 4)

    def test_negative_operands(self):
        self.assertEqual(evaluate("-2 * -3"), 6)
        self.assertEqual(evaluate("10 % -3"), -2)

    def test_nested_parentheses(self):
        self.assertEqual(evaluate("((1 + 2) * (3 - 1)) / 2"), 3)

    def test_whitespace(self):
        self.assertEqual(evaluate("  1   +   2 "), 3)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 / 0")
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 // 0")

    def test_invalid_expressions(self):
        for bad in ["", "   ", "2 +", "hello", "1 2"]:
            with self.assertRaises(ValueError, msg=bad):
                evaluate(bad)

    def test_exponential_function(self):
        self.assertEqual(evaluate("exp(0)"), 1)
        self.assertAlmostEqual(evaluate("exp(1)"), math.e)
        self.assertAlmostEqual(evaluate("exp(2 * 3)"), math.exp(6))
        self.assertAlmostEqual(evaluate("2 * exp(0) + 1"), 3)
        self.assertAlmostEqual(evaluate("exp(exp(0))"), math.e)

    def test_power_exponent_too_large(self):
        with self.assertRaises(OverflowError):
            evaluate("9 ** 9 ** 9")
        # but reasonable large powers still work
        self.assertEqual(evaluate("2 ** 100"), 2 ** 100)

    def test_exp_overflow(self):
        with self.assertRaises(OverflowError):
            evaluate("exp(1000)")

    def test_invalid_function_calls(self):
        for bad in ["exp()", "exp(1, 2)", "exp(x=1)", "foo(1)", "exp"]:
            with self.assertRaises(ValueError, msg=bad):
                evaluate(bad)

    def test_rejects_unsafe_constructs(self):
        for bad in ["__import__('os')", "open('x')", "[1,2]", "x + 1", "True"]:
            with self.assertRaises(ValueError, msg=bad):
                evaluate(bad)


if __name__ == "__main__":
    unittest.main()
