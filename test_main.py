import unittest

from main import format_result, run_expression


class TestFormatResult(unittest.TestCase):
    def test_integral_float_becomes_int(self):
        self.assertEqual(format_result(4.0), 4)
        self.assertEqual(format_result(-2.0), -2)

    def test_non_integral_float_unchanged(self):
        self.assertEqual(format_result(4.5), 4.5)

    def test_int_unchanged(self):
        self.assertEqual(format_result(7), 7)


class TestRunExpression(unittest.TestCase):
    def test_valid_expressions(self):
        self.assertEqual(run_expression("2 + 2"), 4)
        self.assertEqual(run_expression("10 / 4"), 2.5)
        self.assertEqual(run_expression("exp(0)"), 1)
        self.assertEqual(run_expression("2 * (3 + 4)"), 14)

    def test_division_by_zero_returns_error(self):
        self.assertEqual(run_expression("1 / 0"),
                         "Error: cannot divide by zero")
        self.assertEqual(run_expression("1 % 0"),
                         "Error: cannot modulo by zero")

    def test_invalid_expression_returns_error(self):
        for bad in ["", "hello", "2 +", "exp(1, 2)", "foo(1)"]:
            result = run_expression(bad)
            self.assertIsInstance(result, str, msg=bad)
            self.assertTrue(result.startswith("Error:"), msg=bad)

    def test_overflow_returns_error(self):
        self.assertEqual(run_expression("exp(1000)"),
                         "Error: math range error")


if __name__ == "__main__":
    unittest.main()
