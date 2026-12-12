"""Core calculator logic.

Provides basic arithmetic operations plus a safe expression evaluator
built on the ``ast`` module (no ``eval``), so inputs like ``2 * (3 + 4)``
can be computed without executing arbitrary code.
"""

import ast
import operator

from division import divide, floor_divide
from exponential import exponential


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def power(a: float, b: float) -> float:
    # Guard against unbounded integer exponentiation (e.g. 9 ** 9 ** 9),
    # which would otherwise hang the process computing giant ints.
    if isinstance(a, int) and isinstance(b, int) and abs(a) > 1 and b > 10_000:
        raise OverflowError("exponent too large")
    return a ** b


def modulo(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("cannot modulo by zero")
    return a % b


_BINARY_OPS = {
    ast.Add: add,
    ast.Sub: subtract,
    ast.Mult: multiply,
    ast.Div: divide,
    ast.FloorDiv: floor_divide,
    ast.Pow: power,
    ast.Mod: modulo,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

_FUNCTIONS = {
    "exp": exponential,
}


def evaluate(expression: str) -> float:
    """Evaluate a math expression string and return the numeric result.

    Supports +, -, *, /, //, %, **, parentheses, unary +/-, and the
    function exp(x) (e raised to the power x).
    Raises ValueError for malformed or unsupported expressions and
    ZeroDivisionError for division/modulo by zero.
    """
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("expression must be a non-empty string")
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except SyntaxError as exc:
        raise ValueError(f"invalid expression: {expression!r}") from exc
    return _eval_node(tree.body)


def _eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Constant):
        is_number = isinstance(node.value, (int, float))
        if isinstance(node.value, bool) or not is_number:
            raise ValueError(f"unsupported literal: {node.value!r}")
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPS:
        return _BINARY_OPS[type(node.op)](
            _eval_node(node.left), _eval_node(node.right)
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_eval_node(node.operand))
    if isinstance(node, ast.Call):
        return _eval_call(node)
    raise ValueError(f"unsupported expression: {ast.dump(node)}")


def _eval_call(node: ast.Call) -> float:
    if not isinstance(node.func, ast.Name) or node.func.id not in _FUNCTIONS:
        raise ValueError(f"unsupported function: {ast.dump(node.func)}")
    if node.keywords or len(node.args) != 1:
        raise ValueError(f"{node.func.id}() takes exactly one argument")
    return _FUNCTIONS[node.func.id](_eval_node(node.args[0]))
