# CPS 314 – Organization of Programming Languages
## MiniLang Interpreter Technical Report

**Implementation language:** Python  
**Project:** MiniLang Interpreter

## 1. Introduction

This project implements a small interpreter for MiniLang. An interpreter processes a program directly: it analyzes the source code and executes the operations represented by that source. The implementation is organized into lexical analysis, syntax analysis, an abstract syntax tree, runtime environments, and execution.

## 2. Objectives

The implementation aims to:
- Recognize the language's keywords, identifiers, literals, operators, and punctuation.
- Check source structure using a parser.
- Represent programs using abstract syntax tree nodes.
- Store and update variable bindings.
- Execute expressions, conditional statements, loops, and functions.
- Report lexical, syntax, and runtime errors.

## 3. Implementation and program structure

The project is divided into the following modules:

| File | Responsibility |
|---|---|
| `interpreter/tokens.py` | Defines token types and the Token data structure. |
| `interpreter/lexer.py` | Converts source text into a token sequence. |
| `interpreter/ast_nodes.py` | Defines dataclasses representing program syntax. |
| `interpreter/parser.py` | Parses tokens using recursive-descent methods. |
| `interpreter/environment.py` | Stores variable bindings and enclosing scopes. |
| `interpreter/runtime.py` | Evaluates expressions and executes statements. |
| `main.py` | Provides the command-line interface. |

### 3.1 Lexical analysis

The lexer reads the source one character at a time. It groups characters into tokens such as identifiers, integer literals, strings, keywords, operators, and delimiters. It skips whitespace and single-line comments beginning with `//`. Each token stores its line and column to help locate lexical errors.

### 3.2 Syntax analysis

The parser consumes the token sequence and constructs an abstract syntax tree. It uses recursive-descent parsing methods. Expression methods are arranged by precedence: logical OR, logical AND, equality, comparison, addition/subtraction, multiplication/division, unary expressions, and function calls/primary expressions.

### 3.3 Abstract syntax tree

AST nodes represent constructs such as variable declarations, assignments, print statements, blocks, conditionals, loops, function declarations, returns, literals, variables, unary expressions, binary expressions, logical expressions, and function calls.

### 3.4 Variables, binding, and scope

The Environment class stores names and their values. A nested environment refers to an enclosing environment. Variable lookup searches the current environment and then its enclosing environments. Assignment updates the nearest environment containing the variable.

### 3.5 Expressions and operators

The runtime evaluates arithmetic, comparison, equality, and logical expressions. Addition supports two integers or two strings. Arithmetic and comparison operations validate their operands. Division by zero is reported as a runtime error.

### 3.6 Control structures

The interpreter executes if/else statements by evaluating the condition and selecting a branch. A while statement repeatedly evaluates its condition and executes its body while the condition is truthy. Blocks execute in nested environments.

### 3.7 Functions and parameter passing

A function declaration stores its name, parameter list, and body. A call evaluates its arguments, checks the argument count, creates a function environment, binds parameters to argument values, and executes the function body. Return statements transfer a value back to the caller.

## 4. Error handling

The implementation distinguishes:
- **Lexical errors:** unsupported characters, invalid escape sequences, and unterminated strings.
- **Syntax errors:** missing delimiters, invalid expressions, or malformed statements.
- **Runtime errors:** undefined variables, invalid operand types, division by zero, and invalid function calls.

Error messages include source locations for lexical and syntax errors where available.

## 5. Testing

Automated tests are provided in `tests/test_interpreter.py`. They exercise arithmetic precedence, variable assignment, conditional execution, loops, function parameters and return values, undefined-variable errors, and division-by-zero errors.

Run the test suite from the project root:

```powershell
python -m unittest discover -s tests -v
```

A GitHub Actions workflow runs the same command for pushes to the main and feature branches and for pull requests targeting main. The first recorded CI run completed successfully.

## 6. Sample programs

Three sample programs are included:
1. `examples/01_basics.mini` demonstrates variables, strings, arithmetic, and output.
2. `examples/02_control_flow.mini` demonstrates a while loop and if/else selection.
3. `examples/03_functions.mini` demonstrates function declarations, parameters, calls, and return values.

## 7. Running the interpreter

Install Python 3.10 or newer. From the repository root, run a sample file:

```powershell
python main.py examples/01_basics.mini
```

The interpreter can be run against any MiniLang source file supplied as the command-line argument.

## 8. Limitations and possible improvements

The current implementation supports integer numeric literals but does not include decimal literal syntax. It does not currently provide arrays, user input, classes, modules, or built-in library functions. Future work could add these features, improve parser recovery, and expand automated tests for edge cases.

## 9. Conclusion

The project demonstrates the main stages of a language interpreter: tokenization, parsing, AST construction, environment management, and execution. The modular design makes each stage easier to understand, test, and extend.
