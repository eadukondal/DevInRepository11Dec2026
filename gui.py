"""Graphical user interface for the calculator app (tkinter).

Usage:
    python gui.py          # launch the GUI directly
    python main.py --gui   # launch via the CLI entry point
"""

import tkinter as tk
from tkinter import font as tkfont

from calculator import evaluate
from main import format_result

_OPERATORS = "+-*/%"

# (label, style, value): value is text to insert, or an action name.
_BUTTONS = [
    [("C", "clear", "clear"), ("(", "paren", "("), (")", "paren", ")"),
     ("⌫", "clear", "backspace")],
    [("7", "digit", "7"), ("8", "digit", "8"), ("9", "digit", "9"),
     ("÷", "op", "/")],
    [("4", "digit", "4"), ("5", "digit", "5"), ("6", "digit", "6"),
     ("×", "op", "*")],
    [("1", "digit", "1"), ("2", "digit", "2"), ("3", "digit", "3"),
     ("−", "op", "-")],
    [("0", "digit", "0"), (".", "digit", "."), ("%", "op", "%"),
     ("+", "op", "+")],
    [("xʸ", "op", "**"), ("eˣ", "op", "exp("), ("=", "equals", "=")],
]

_STYLES = {
    "digit":  {"bg": "#ffffff", "fg": "#222222",
               "activebackground": "#e8e8e8"},
    "op":     {"bg": "#fdebd0", "fg": "#b9770e",
               "activebackground": "#fad7a0"},
    "paren":  {"bg": "#f2f3f4", "fg": "#555555",
               "activebackground": "#e5e7e9"},
    "clear":  {"bg": "#f5b7b1", "fg": "#943126",
               "activebackground": "#f1948a"},
    "equals": {"bg": "#2e86de", "fg": "#ffffff",
               "activebackground": "#1b6dc1"},
}


class CalculatorGUI(tk.Tk):
    """Tkinter calculator that evaluates full expressions."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)

        self._expression = tk.StringVar()
        self._just_evaluated = False
        self._last_was_error = False

        display = tk.Entry(
            self, textvariable=self._expression, justify="right",
            font=tkfont.Font(family="Helvetica", size=24),
            state="readonly", readonlybackground="white", fg="#222222",
            bd=10, relief="flat",
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew",
                     padx=10, pady=(12, 4), ipady=6)

        self._build_buttons()
        self.bind("<Key>", self._on_key)

    def _build_buttons(self) -> None:
        btn_font = tkfont.Font(family="Helvetica", size=16)
        for r, row in enumerate(_BUTTONS, start=1):
            c = 0
            for label, style, value in row:
                colspan = 4 - c if value == "=" else 1
                btn = tk.Button(
                    self, text=label, font=btn_font, bd=0, height=2,
                    command=lambda v=value: self._press(v), **_STYLES[style],
                )
                btn.grid(row=r, column=c, columnspan=colspan,
                         sticky="nsew", padx=4, pady=4)
                c += colspan
        for col in range(4):
            self.columnconfigure(col, weight=1, uniform="btn")

    def _press(self, value: str) -> None:
        if value == "clear":
            self._expression.set("")
            self._just_evaluated = False
            self._last_was_error = False
        elif value == "backspace":
            if self._just_evaluated:
                self._expression.set("")
                self._just_evaluated = False
                self._last_was_error = False
            else:
                self._expression.set(self._expression.get()[:-1])
        elif value == "=":
            self._equals()
        else:
            self._insert(value)

    def _insert(self, text: str) -> None:
        if self._just_evaluated:
            # After a result: an operator continues the calculation,
            # anything else (or an error) starts a fresh expression.
            if self._last_was_error or text[0] not in _OPERATORS:
                self._expression.set("")
            self._just_evaluated = False
            self._last_was_error = False
        self._expression.set(self._expression.get() + text)

    def _equals(self) -> None:
        expression = self._expression.get()
        if not expression or self._just_evaluated:
            return
        try:
            result = format_result(evaluate(expression))
            self._expression.set(str(result))
            self._last_was_error = False
        except (ValueError, ZeroDivisionError, OverflowError) as exc:
            self._expression.set(f"Error: {exc}")
            self._last_was_error = True
        self._just_evaluated = True

    def _on_key(self, event: "tk.Event") -> None:
        char = event.char
        if char in "0123456789.+-*/%()":
            self._insert(char)
        elif char == "^":
            self._insert("**")
        elif char in "=\r":
            self._equals()
        elif event.keysym == "BackSpace":
            self._press("backspace")
        elif event.keysym == "Escape":
            self._press("clear")


def main() -> int:
    """Launch the calculator GUI."""
    app = CalculatorGUI()
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
