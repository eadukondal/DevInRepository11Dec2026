"""Command-line interface for the calculator app.

Usage:
    python main.py                # interactive mode
    python main.py "2 * (3 + 4)"  # evaluate a single expression
    python main.py --gui          # launch the tkinter GUI
"""

import sys
from typing import List, Union

from calculator import evaluate

Number = Union[int, float]


def format_result(value: Number) -> Number:
    """Display integral floats as ints (e.g. 4.0 -> 4)."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def run_expression(expression: str) -> Union[Number, str]:
    """Evaluate an expression, returning the result or an error string."""
    try:
        return format_result(evaluate(expression))
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        return f"Error: {exc}"


def interactive() -> None:
    """Run the read-eval-print loop until the user quits."""
    print("Calculator — enter an expression, or 'quit' to exit.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line.lower() in {"quit", "exit", "q"}:
            break
        print(run_expression(line))


def main(argv: List[str]) -> int:
    """Entry point: evaluate argv expressions or start interactive mode."""
    if len(argv) > 1:
        if argv[1] in {"--gui", "-g"}:
            from gui import main as gui_main
            return gui_main()
        print(run_expression(" ".join(argv[1:])))
        return 0
    interactive()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
