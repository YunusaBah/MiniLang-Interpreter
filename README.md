# MiniLang Interpreter

A small tree-walking interpreter for MiniLang, implemented in Python for CPS 314 – Organization of Programming Languages.

## Requirements

- Python 3.10 or newer
- No third-party runtime or parsing packages are required

## Run a program

From the repository root:

```powershell
python main.py examples/01_basics.mini
python main.py examples/02_control_flow.mini
python main.py examples/03_functions.mini
```

The interpreter reads a MiniLang source file, tokenizes it, parses it into an abstract syntax tree, and executes the resulting program.

## MiniLang language features

- Variables: `let total = 10;`
- Assignment: `total = total + 5;`
- Integers, strings, and booleans (`true`, `false`)
- Arithmetic: `+`, `-`, `*`, `/`
- Comparisons: `==`, `!=`, `<`, `<=`, `>`, `>=`
- Logical keywords: `AND`, `OR`, `NOT`
- Output: `print expression;`
- Conditions: `if (condition) statement else statement`
- Loops: `while (condition) statement`
- Blocks: `{ statement ... }`
- Functions: `function name(parameter) { ... }`
- Return statements: `return expression;`
- Single-line comments beginning with `//`

Statements end with a semicolon, except compound statements and function declarations.

### Example

```text
function square(number) {
    return number * number;
}

let value = 6;
if (value > 0) {
    print square(value);
} else {
    print 0;
}
```

## Project structure

```text
.
├── interpreter/
│   ├── __init__.py
│   ├── tokens.py
│   ├── lexer.py
│   ├── ast_nodes.py
│   ├── parser.py
│   ├── environment.py
│   └── runtime.py
├── examples/
│   ├── 01_basics.mini
│   ├── 02_control_flow.mini
│   └── 03_functions.mini
├── tests/
│   └── test_interpreter.py
├── .github/workflows/
│   └── tests.yml
└── main.py
```

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

The same test command runs automatically in GitHub Actions for pushes to `main` and `feature/**`, and for pull requests targeting `main`.

## Architecture

1. **Lexer** – converts source characters into tokens and records source locations.
2. **Parser** – applies recursive-descent parsing and operator precedence to build AST nodes.
3. **AST** – represents statements and expressions as Python dataclasses.
4. **Environment** – stores variable bindings and links nested scopes to their enclosing environment.
5. **Runtime** – evaluates expressions and executes statements, blocks, loops, conditionals, and functions.
6. **CLI** – loads a source file and reports lexical, syntax, runtime, and file errors.

## Error handling

The implementation reports lexical errors with line and column information, syntax errors with token location, and runtime errors for undefined variables, invalid operations, wrong function argument counts, and division by zero.

## Current language boundaries

MiniLang currently uses integer numeric literals (no decimal literal syntax), string literals in double quotes, and the logical keywords `AND`, `OR`, and `NOT`. Functions use positional arguments. There are no built-in input, arrays, classes, or modules in this implementation.
