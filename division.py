"""Division operations.

Provides true division (``/``) and floor division (``//``) for the
calculator's expression evaluator.
"""


def divide(a: float, b: float) -> float:
    """Return a divided by b.

    Raises ZeroDivisionError if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


def floor_divide(a: float, b: float) -> float:
    """Return a floor-divided by b.

    Raises ZeroDivisionError if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("cannot floor-divide by zero")
    return a // b
