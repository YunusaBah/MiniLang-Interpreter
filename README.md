# MiniLang Interpreter

A small interpreter for the MiniLang programming language, implemented in Python for CPS 314 – Organization of Programming Languages.

## Project status

Implementation is in progress. The interpreter will include lexical analysis, syntax analysis, runtime environments, functions, control flow, and error handling as specified by the assignment.

## Requirements

- Python 3.10 or newer
- No third-party parser or interpreter libraries

## Run

Run the interpreter from the project root:

```powershell
python main.py examples/basic.min
```

## Project structure

```text
interpreter/   Lexer, parser, AST, runtime environment, and interpreter
examples/      MiniLang demonstration programs
tests/         Automated tests
main.py        Command-line entry point
README.md      Project instructions
CPS314_Report.pdf  Technical report (added after implementation)
```
