"""Convert MiniLang source text into a sequence of tokens."""

from interpreter.tokens import Token, TokenType


class LexerError(Exception):
    """Raised when source text contains an invalid lexical construct."""


class Lexer:
    KEYWORDS = {
        "let": TokenType.LET,
        "print": TokenType.PRINT,
        "if": TokenType.IF,
        "else": TokenType.ELSE,
        "while": TokenType.WHILE,
        "function": TokenType.FUNCTION,
        "return": TokenType.RETURN,
        "true": TokenType.TRUE,
        "false": TokenType.FALSE,
        "AND": TokenType.AND,
        "OR": TokenType.OR,
        "NOT": TokenType.NOT,
    }

    SINGLE_CHARACTER_TOKENS = {
        "+": TokenType.PLUS,
        "-": TokenType.MINUS,
        "*": TokenType.MULTIPLY,
        "/": TokenType.DIVIDE,
        "(": TokenType.LEFT_PAREN,
        ")": TokenType.RIGHT_PAREN,
        "{": TokenType.LEFT_BRACE,
        "}": TokenType.RIGHT_BRACE,
        ";": TokenType.SEMICOLON,
        ",": TokenType.COMMA,
    }

    def __init__(self, source: str):
        self.source = source
        self.tokens: list[Token] = []
        self.current = 0
        self.line = 1
        self.column = 1
        self.start = 0
        self.start_line = 1
        self.start_column = 1

    def scan_tokens(self) -> list[Token]:
        """Scan the complete source and append an EOF token."""
        while not self._is_at_end():
            self.start = self.current
            self.start_line = self.line
            self.start_column = self.column
            self._scan_token()

        self.tokens.append(Token(TokenType.EOF, "", None, self.line, self.column))
        return self.tokens

    def _scan_token(self) -> None:
        char = self._advance()

        if char in (" ", "\r", "\t", "\n"):
            return

        if char == "/" and self._match("/"):
            while self._peek() not in ("\n", "\0"):
                self._advance()
            return

        if char in self.SINGLE_CHARACTER_TOKENS:
            self._add_token(self.SINGLE_CHARACTER_TOKENS[char])
            return

        if char == "=":
            self._add_token(TokenType.EQUAL_EQUAL if self._match("=") else TokenType.EQUAL)
            return
        if char == "!":
            if self._match("="):
                self._add_token(TokenType.NOT_EQUAL)
                return
            self._error("Unexpected '!'. Use '!=' for inequality.")
        if char == "<":
            self._add_token(TokenType.LESS_EQUAL if self._match("=") else TokenType.LESS)
            return
        if char == ">":
            self._add_token(TokenType.GREATER_EQUAL if self._match("=") else TokenType.GREATER)
            return
        if char == '"':
            self._scan_string()
            return
        if char.isdigit():
            self._scan_integer()
            return
        if char.isalpha() or char == "_":
            self._scan_identifier()
            return

        self._error(f"Unexpected character {char!r}.")

    def _scan_string(self) -> None:
        value: list[str] = []
        while not self._is_at_end() and self._peek() != '"':
            char = self._advance()
            if char == "\\":
                if self._is_at_end():
                    self._error("Unterminated escape sequence in string.")
                escaped = self._advance()
                escapes = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}
                if escaped not in escapes:
                    self._error(f"Unsupported escape sequence \\{escaped}.")
                value.append(escapes[escaped])
            else:
                value.append(char)

        if self._is_at_end():
            self._error("Unterminated string.")

        self._advance()  # Closing quote
        self._add_token(TokenType.STRING, "".join(value))

    def _scan_integer(self) -> None:
        while self._peek().isdigit():
            self._advance()
        text = self.source[self.start:self.current]
        self._add_token(TokenType.INTEGER, int(text))

    def _scan_identifier(self) -> None:
        while self._peek().isalnum() or self._peek() == "_":
            self._advance()
        text = self.source[self.start:self.current]
        token_type = self.KEYWORDS.get(text, TokenType.IDENTIFIER)
        literal = True if token_type == TokenType.TRUE else False if token_type == TokenType.FALSE else None
        self._add_token(token_type, literal)

    def _add_token(self, token_type: TokenType, literal: object = None) -> None:
        lexeme = self.source[self.start:self.current]
        self.tokens.append(Token(token_type, lexeme, literal, self.start_line, self.start_column))

    def _advance(self) -> str:
        char = self.source[self.current]
        self.current += 1
        if char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return char

    def _peek(self) -> str:
        return "\0" if self._is_at_end() else self.source[self.current]

    def _match(self, expected: str) -> bool:
        if self._is_at_end() or self.source[self.current] != expected:
            return False
        self._advance()
        return True

    def _is_at_end(self) -> bool:
        return self.current >= len(self.source)

    def _error(self, message: str) -> None:
        raise LexerError(
            f"Lexer error at line {self.start_line}, column {self.start_column}: {message}"
        )
