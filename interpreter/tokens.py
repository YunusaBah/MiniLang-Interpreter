"""Token definitions used by the MiniLang lexer and parser."""

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    # Keywords
    LET = auto()
    PRINT = auto()
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    FUNCTION = auto()
    RETURN = auto()
    TRUE = auto()
    FALSE = auto()
    AND = auto()
    OR = auto()
    NOT = auto()

    # Identifiers and literal values
    IDENTIFIER = auto()
    INTEGER = auto()
    STRING = auto()

    # Arithmetic and comparison operators
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    EQUAL = auto()
    EQUAL_EQUAL = auto()
    NOT_EQUAL = auto()
    LESS = auto()
    GREATER = auto()
    LESS_EQUAL = auto()
    GREATER_EQUAL = auto()

    # Delimiters
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()
    LEFT_BRACE = auto()
    RIGHT_BRACE = auto()
    SEMICOLON = auto()
    COMMA = auto()

    EOF = auto()


@dataclass(frozen=True)
class Token:
    """A lexical unit with its source location."""

    type: TokenType
    lexeme: str
    literal: object
    line: int
    column: int

    def __str__(self) -> str:
        return (
            f"Token({self.type.name}, {self.lexeme!r}, {self.literal!r}, "
            f"line={self.line}, column={self.column})"
        )
