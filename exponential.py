"""Exponential math functions.

Provides e^x (Euler's number raised to a power) for use by the
calculator's expression evaluator via ``exp(x)``.
"""

import math


def exponential(x: float) -> float:
    """Return e raised to the power x.

    Raises OverflowError if the result is too large to represent.
    """
    return math.exp(x)
