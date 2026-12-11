# Calculator App

A simple calculator written in Python. It evaluates arithmetic expressions
safely (no `eval`) using the `ast` module.

Implements [issue #1](https://github.com/eadukondal/DevInRepository11Dec2026/issues/1).

## Features

- Operators: `+`, `-`, `*`, `/`, `%`, `**`
- Parentheses and standard operator precedence
- Unary `+` / `-` (e.g. `-(3 + 2)`)
- Interactive REPL or single-expression mode
- Clear errors for invalid input and division by zero

## Requirements

Python 3.8+. No third-party dependencies.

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

## Project layout

| File                | Purpose                                        |
|---------------------|------------------------------------------------|
| `calculator.py`     | Arithmetic ops + safe expression evaluator     |
| `main.py`           | CLI (interactive REPL and one-shot expression) |
| `test_calculator.py`| Unit tests                                     |

## Running tests

```bash
python -m unittest test_calculator -v
```
