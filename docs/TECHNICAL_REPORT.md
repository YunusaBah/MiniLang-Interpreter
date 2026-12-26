# CPS 314 – Organization of Programming Languages
## MiniLang Interpreter Technical Report

**Instructor:** Mr. H. Jallow  
**Course code:** CPS 314  
**Assignment:** Design and Implementation of a Mini Programming Language Interpreter  
**Implementation language:** Python  
**Project:** MiniLang Interpreter

## A. Introduction

This project designs and implements an interpreter for MiniLang, a small programming language created for the CPS 314 assignment. An interpreter reads source code, analyzes its structure, and executes the operations represented by that code. The implementation uses Python and separates the work into lexical analysis, syntax analysis, abstract syntax tree construction, environment management, and runtime execution.

## B. Language Design

### B.1 Syntax and semantics

MiniLang programs are made up of declarations and statements. Variable declarations use `let`, output uses `print`, conditional execution uses `if` and `else`, repetition uses `while`, and user-defined functions use `function` and `return`. Most simple statements end with a semicolon. Blocks are enclosed in braces.

Syntax describes the valid arrangement of tokens in a program. Semantics describes what those valid constructions mean when executed. For example, `let score = 10;` is a declaration syntactically, and its meaning is to evaluate the initializer and bind the resulting value to the name `score`.

### B.2 BNF grammar

The formal grammar is provided in [GRAMMAR.md](GRAMMAR.md). It specifies declarations, statements, function definitions, expressions, operator precedence, calls, literals, and identifiers using an EBNF notation (an extended form of BNF).

### B.3 Data types and operators

MiniLang supports:
- **Integer:** whole-number values, for example `25`.
- **String:** text enclosed in double quotation marks, for example `"Hello"`.
- **Boolean:** `true` and `false`.

Arithmetic operators are `+`, `-`, `*`, and `/`. Comparison operators are `==`, `!=`, `>`, `<`, `>=`, and `<=`. Logical operators are the uppercase keywords `AND`, `OR`, and `NOT`. The parser separates expression levels so multiplication and division bind more tightly than addition and subtraction; comparison, equality, and logical operations are evaluated at their respective lower-precedence levels.

## C. Implementation

### C.1 Lexer

The lexer scans source text character by character and groups characters into tokens. It recognizes the required keywords, identifiers, integer literals, quoted strings, operators, parentheses, braces, commas, and semicolons. It skips whitespace and single-line comments beginning with `//`. Tokens retain line and column information. Invalid characters, invalid escape sequences, and unterminated strings produce lexical errors.

### C.2 Parser

The parser uses recursive-descent methods. It consumes the token list and checks the program against the language grammar. It builds an abstract syntax tree (AST), which represents declarations, assignments, print statements, blocks, conditionals, loops, functions, returns, and expressions. Separate expression parsing methods implement operator precedence. Invalid syntax produces a message containing the source location and the expected construct.

### C.3 Variables and functions

The `Environment` data structure stores variable names and values in a dictionary. A nested environment keeps a reference to its enclosing environment. Variable lookup searches the current environment first and then follows enclosing environments. Assignment updates the nearest environment in which the variable is already defined.

A function declaration stores its parameters and body as a function object. When a function is called, the interpreter evaluates each argument and binds the resulting value to the corresponding parameter in a new call environment. This is call-by-value parameter passing. The function body executes in that environment, and a return statement sends its value back to the caller. Functions are stored in the same environment as other bindings, which also allows a function to call itself recursively.

### C.4 Scoping and runtime environment

MiniLang uses lexical (static) scoping. A function retains the environment in which it was declared. When a name is referenced, the interpreter searches the current local environment and then the enclosing environments. This allows functions to access visible outer bindings while keeping local variables separate from the global environment. Each function call receives its own parameter/local environment.

### C.5 Interpreter execution

The runtime is a tree-walking interpreter. It visits AST nodes and evaluates expressions or executes statements. It evaluates conditions to choose an `if` branch, repeats a `while` body while its condition remains true, and evaluates function calls using their stored declarations and closures. The command-line entry point reads a MiniLang source file and passes it through the lexer, parser, and interpreter.

## D. Testing and Results

Automated tests are stored in `tests/test_interpreter.py`. They cover successful execution and expected errors, including:

| Test case | Expected result |
|---|---|
| Arithmetic precedence: `2 + 3 * 4` | Prints `14`. |
| Variable declaration and assignment | Updated value is printed. |
| Conditional statement | Only the selected branch executes. |
| While loop | Repeats and prints the expected sequence. |
| Function call and return | The returned value is printed. |
| Recursive factorial function | `factorial(5)` prints `120`. |
| Call-by-value parameter passing | Changing a parameter does not change the caller's variable. |
| Undefined variable | Runtime error is reported. |
| Division by zero | Runtime error is reported. |
| Incorrect function argument count | Runtime error is reported. |
| Undefined function | Runtime error is reported. |
| Incompatible operand types | Runtime error is reported. |
| Invalid syntax | Parser error is reported. |

Run all tests from the project root:

```powershell
python -m unittest discover -s tests -v
```

Run the three supplied sample programs:

```powershell
python main.py examples/01_basics.mini
python main.py examples/02_control_flow.mini
python main.py examples/03_functions.mini
```

For the final submission, capture terminal screenshots showing at least one successful sample execution and at least two error scenarios (for example, division by zero and an undefined variable). These screenshots should be placed in the submission's screenshots folder.

## E. Challenges and Lessons Learned

One major challenge was separating syntax recognition from program execution. The lexer must identify tokens without deciding what a complete statement means, while the parser must organize those tokens into a valid structure. Another challenge was implementing nested environments so that local variables, global variables, and function parameters obey lexical scoping rules. Function calls also required a separate environment and a return mechanism that transfers control back to the caller. Testing invalid programs was important because a program can be syntactically valid but still fail during execution, such as when it divides by zero or uses incompatible operand types.

The project demonstrates how a programming language implementation combines formal grammar, tokenization, parsing, data representation, binding, scope, parameter passing, and execution. It also highlights the importance of testing each interpreter stage independently and testing complete programs end to end.

## F. Conclusion

The MiniLang interpreter demonstrates the main stages involved in implementing a small programming language. It includes a lexer, recursive-descent parser, formal grammar, AST, runtime environments, lexical scoping, call-by-value functions, recursion, control structures, and error handling. The implementation provides a practical demonstration of the programming language concepts covered in CPS 314.

## References

- CPS 314 – Organization of Programming Languages, Mini Programming Language Interpreter Assignment, Instructor Mr. H. Jallow.
- Python 3 documentation: https://docs.python.org/3/
