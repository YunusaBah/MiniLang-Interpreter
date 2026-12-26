"""Command-line entry point for the MiniLang interpreter."""
import argparse
from pathlib import Path
import sys

from interpreter.lexer import Lexer, LexerError
from interpreter.parser import Parser, ParseError
from interpreter.runtime import Interpreter
from interpreter.environment import RuntimeError_


def run_source(source: str, output=print) -> None:
    tokens = Lexer(source).scan_tokens()
    program = Parser(tokens).parse()
    Interpreter(output=output).interpret(program)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Run a MiniLang source file.")
    parser.add_argument("file", type=Path, help="Path to a .mini source file")
    args = parser.parse_args(argv)
    try:
        run_source(args.file.read_text(encoding="utf-8"))
    except (OSError, LexerError, ParseError, RuntimeError_) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
