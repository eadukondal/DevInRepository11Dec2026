"""Command-line interface for the calculator app.

Usage:
    python main.py                # interactive mode
    python main.py "2 * (3 + 4)"  # evaluate a single expression
    python main.py --gui          # launch the tkinter GUI
"""

import sys

from calculator import evaluate


def format_result(value):
    """Display integral floats as ints (e.g. 4.0 -> 4)."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def run_expression(expression):
    try:
        return format_result(evaluate(expression))
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        return f"Error: {exc}"


def interactive():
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


def main(argv):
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
