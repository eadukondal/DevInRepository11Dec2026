# Calculator App

A simple calculator written in Python. It evaluates arithmetic expressions
safely (no `eval`) using the `ast` module.

Implements [issue #1](https://github.com/eadukondal/DevInRepository11Dec2026/issues/1).

## Features

- Operators: `+`, `-`, `*`, `/`, `//`, `%`, `**`
- Functions: `exp(x)` (e raised to the power x)
- Parentheses and standard operator precedence
- Unary `+` / `-` (e.g. `-(3 + 2)`)
- Interactive REPL or single-expression mode
- Graphical interface (tkinter) with button and keyboard input
- Clear errors for invalid input and division by zero

## Requirements

Python 3.8+. No third-party dependencies. The GUI needs tkinter
(`sudo apt install python3-tk` on Debian/Ubuntu; bundled with Python
on Windows and macOS).

## Usage

Interactive mode:

```bash
python main.py
```

```
Calculator — enter an expression, or 'quit' to exit.
> 2 + 3 * 4
14
> (2 + 3) * 4
20
> quit
```

Single expression:

```bash
python main.py "2 * (3 + 4)"
# 14
```

GUI mode:

```bash
python gui.py
# or
python main.py --gui
```

Click the on-screen buttons or type on the keyboard: digits, operators,
`(` `)`, `^` (power), `Enter`/`=` to evaluate, `Backspace` to delete, and
`Esc` to clear.

## Project layout

| File                | Purpose                                        |
|---------------------|------------------------------------------------|
| `calculator.py`     | Arithmetic ops + safe expression evaluator     |
| `exponential.py`    | Exponential function (`exp(x)` = e^x)          |
| `division.py`       | Division operations (`/`, `//`)                |
| `main.py`           | CLI (interactive REPL and one-shot expression) |
| `gui.py`            | tkinter GUI                                    |
| `test_calculator.py`| Unit tests                                     |

## Running tests

```bash
python -m unittest test_calculator -v
```
