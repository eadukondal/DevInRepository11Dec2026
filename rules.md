# Python Coding Rules

All Python code in this repository must follow [PEP 8](https://peps.python.org/pep-0008/).
The rules below summarize the standards; where in doubt, defer to PEP 8.

## Code Layout

- Use **4 spaces** per indentation level. Never mix tabs and spaces.
- Limit lines to **79 characters** (72 for docstrings/comments).
- Surround top-level functions and classes with **2 blank lines**;
  methods inside a class with **1 blank line**.
- Use blank lines sparingly inside functions to indicate logical sections.
- Put a newline at the end of every file.
- When breaking lines, prefer Python's implied continuation inside
  parentheses/brackets/braces over a backslash.
- Break before binary operators so operators sit next to their operands:

  ```python
  total = (
      first_value
      + second_value
      - third_value
  )
  ```

## Imports

- One import per line; place them at the top of the file, after the
  module docstring.
- Order: standard library, then third-party, then local application —
  each group separated by a blank line.
- Use absolute imports. Avoid `from module import *`.
- Remove unused imports.
- Wildcard imports, conditional imports, and imports inside functions
  are not allowed without a clear, documented reason.

## Whitespace

- No trailing whitespace on any line.
- No spaces inside parentheses, brackets, or braces, and no space before
  a comma, colon, or semicolon.
- One space around binary operators (`=`, `+`, `-`, `*`, `==`, etc.).
- No spaces around `=` in keyword arguments or default parameter values:

  ```python
  def evaluate(expression, mode="eval"):
  ```

- When mixing operators of different precedence, add space around the
  lowest-precedence operators only: `x = a*b + c*d` -> `x = a * b + c * d`.

## Naming

- Functions, methods, variables: `snake_case`
- Classes, exceptions: `PascalCase`
- Constants: `UPPER_CASE_WITH_UNDERSCORES`
- Internal-only names: leading `_underscore`
- Never use `l`, `O`, or `I` as single-character names.
- Module and package names: short, lowercase, preferably without
  underscores.
- Do not shadow builtins (`list`, `str`, `id`, `type`, ...).

## Comments and Docstrings

- Comments must be complete sentences, kept up to date, and explain
  *why*, not restate *what* the code does.
- Inline comments: at least two spaces after the code, one space after `#`.
- Every public module, function, class, and method must have a docstring
  ([PEP 257](https://peps.python.org/pep-0257/) style, triple-quoted).
- For one-line docstrings, keep the closing `"""` on the same line;
  for multi-line docstrings, put it on its own line.

## Programming Practices

- Compare to singletons (`None`, `True`, `False`) with `is` / `is not`.
- Use `isinstance()` instead of comparing types directly.
- Catch specific exceptions; never use a bare `except:`.
- Two-line `try` blocks are fine, but keep the code inside `try` minimal.
- Use `with` for files and other resources that need cleanup.
- Return consistently: either all branches return a value or none do.
- Prefer `"".join()` over `+` for building strings in loops.
- Use `if seq:` / `if not seq:` for empty-sequence checks.
- No `eval`/`exec` on untrusted input.
- Mutable defaults are forbidden as function arguments; use `None`
  and assign inside the function body.

## Formatting & Linting

- Code should be checked with a PEP 8-compliant tool before merging.
  Recommended: `flake8`, `pycodestyle`, or `ruff check`.
- Tests run with: `python3 -m unittest test_calculator -v`
