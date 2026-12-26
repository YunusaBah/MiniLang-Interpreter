"""Recursive-descent parser for MiniLang."""
from __future__ import annotations

from .ast_nodes import (
    Assignment, Binary, Block, Call, ExpressionStatement, FunctionDeclaration,
    IfStatement, LetStatement, Literal, Logical, PrintStatement, Program,
    ReturnStatement, Unary, Variable, WhileStatement,
)
from .tokens import Token, TokenType


class ParseError(Exception):
    """Raised when the token stream does not match MiniLang grammar."""


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.current = 0

    def parse(self) -> Program:
        statements = []
        while not self._is_at_end():
            statements.append(self._declaration())
        return Program(statements)

    def _declaration(self):
        try:
            if self._match(TokenType.FUNCTION):
                return self._function_declaration()
            if self._match(TokenType.LET):
                return self._let_declaration()
            return self._statement()
        except ParseError:
            self._synchronize()
            raise

    def _function_declaration(self):
        name = self._consume(TokenType.IDENTIFIER, "Expected function name.")
        self._consume(TokenType.LEFT_PAREN, "Expected '(' after function name.")
        parameters = []
        if not self._check(TokenType.RIGHT_PAREN):
            while True:
                if len(parameters) >= 255:
                    raise self._error(self._peek(), "A function cannot have more than 255 parameters.")
                parameters.append(self._consume(TokenType.IDENTIFIER, "Expected parameter name.").lexeme)
                if not self._match(TokenType.COMMA):
                    break
        self._consume(TokenType.RIGHT_PAREN, "Expected ')' after parameters.")
        self._consume(TokenType.LEFT_BRACE, "Expected '{' before function body.")
        body = self._block_contents()
        return FunctionDeclaration(name.lexeme, parameters, Block(body))

    def _let_declaration(self):
        name = self._consume(TokenType.IDENTIFIER, "Expected variable name.")
        self._consume(TokenType.EQUAL, "Expected '=' after variable name.")
        initializer = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';' after variable declaration.")
        return LetStatement(name.lexeme, initializer)

    def _statement(self):
        if self._match(TokenType.PRINT):
            return self._print_statement()
        if self._match(TokenType.IF):
            return self._if_statement()
        if self._match(TokenType.WHILE):
            return self._while_statement()
        if self._match(TokenType.RETURN):
            return self._return_statement()
        if self._match(TokenType.LEFT_BRACE):
            return Block(self._block_contents())
        if self._check(TokenType.IDENTIFIER) and self._check_next(TokenType.EQUAL):
            return self._assignment()
        return self._expression_statement()

    def _block_contents(self):
        statements = []
        while not self._check(TokenType.RIGHT_BRACE) and not self._is_at_end():
            statements.append(self._declaration())
        self._consume(TokenType.RIGHT_BRACE, "Expected '}' after block.")
        return statements

    def _print_statement(self):
        expression = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';' after value.")
        return PrintStatement(expression)

    def _if_statement(self):
        self._consume(TokenType.LEFT_PAREN, "Expected '(' after 'if'.")
        condition = self._expression()
        self._consume(TokenType.RIGHT_PAREN, "Expected ')' after condition.")
        then_branch = self._statement()
        else_branch = self._statement() if self._match(TokenType.ELSE) else None
        return IfStatement(condition, then_branch, else_branch)

    def _while_statement(self):
        self._consume(TokenType.LEFT_PAREN, "Expected '(' after 'while'.")
        condition = self._expression()
        self._consume(TokenType.RIGHT_PAREN, "Expected ')' after condition.")
        return WhileStatement(condition, self._statement())

    def _return_statement(self):
        value = None if self._check(TokenType.SEMICOLON) else self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';' after return value.")
        return ReturnStatement(value)

    def _assignment(self):
        name = self._advance().lexeme
        self._consume(TokenType.EQUAL, "Expected '=' in assignment.")
        value = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';' after assignment.")
        return Assignment(name, value)

    def _expression_statement(self):
        expression = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';' after expression.")
        return ExpressionStatement(expression)

    def _expression(self):
        return self._or()

    def _or(self):
        expression = self._and()
        while self._match(TokenType.OR):
            operator = self._previous().lexeme
            expression = Logical(expression, operator, self._and())
        return expression

    def _and(self):
        expression = self._equality()
        while self._match(TokenType.AND):
            operator = self._previous().lexeme
            expression = Logical(expression, operator, self._equality())
        return expression

    def _equality(self):
        expression = self._comparison()
        while self._match(TokenType.BANG_EQUAL, TokenType.EQUAL_EQUAL):
            operator = self._previous().lexeme
            expression = Binary(expression, operator, self._comparison())
        return expression

    def _comparison(self):
        expression = self._term()
        while self._match(TokenType.GREATER, TokenType.GREATER_EQUAL, TokenType.LESS, TokenType.LESS_EQUAL):
            operator = self._previous().lexeme
            expression = Binary(expression, operator, self._term())
        return expression

    def _term(self):
        expression = self._factor()
        while self._match(TokenType.MINUS, TokenType.PLUS):
            operator = self._previous().lexeme
            expression = Binary(expression, operator, self._factor())
        return expression

    def _factor(self):
        expression = self._unary()
        while self._match(TokenType.SLASH, TokenType.STAR, TokenType.PERCENT):
            operator = self._previous().lexeme
            expression = Binary(expression, operator, self._unary())
        return expression

    def _unary(self):
        if self._match(TokenType.NOT, TokenType.BANG, TokenType.MINUS):
            operator = self._previous().lexeme
            return Unary(operator, self._unary())
        return self._call()

    def _call(self):
        expression = self._primary()
        while self._match(TokenType.LEFT_PAREN):
            arguments = []
            if not self._check(TokenType.RIGHT_PAREN):
                while True:
                    if len(arguments) >= 255:
                        raise self._error(self._peek(), "A call cannot have more than 255 arguments.")
                    arguments.append(self._expression())
                    if not self._match(TokenType.COMMA):
                        break
            paren = self._consume(TokenType.RIGHT_PAREN, "Expected ')' after arguments.")
            expression = Call(expression, arguments)
        return expression

    def _primary(self):
        if self._match(TokenType.FALSE):
            return Literal(False)
        if self._match(TokenType.TRUE):
            return Literal(True)
        if self._match(TokenType.INTEGER, TokenType.STRING):
            return Literal(self._previous().literal)
        if self._match(TokenType.IDENTIFIER):
            return Variable(self._previous().lexeme)
        if self._match(TokenType.LEFT_PAREN):
            expression = self._expression()
            self._consume(TokenType.RIGHT_PAREN, "Expected ')' after expression.")
            return expression
        raise self._error(self._peek(), "Expected an expression.")

    def _match(self, *types):
        for token_type in types:
            if self._check(token_type):
                self._advance()
                return True
        return False

    def _consume(self, token_type, message):
        if self._check(token_type):
            return self._advance()
        raise self._error(self._peek(), message)

    def _check(self, token_type):
        if self._is_at_end():
            return token_type == TokenType.EOF
        return self._peek().type == token_type

    def _check_next(self, token_type):
        return self.current + 1 < len(self.tokens) and self.tokens[self.current + 1].type == token_type

    def _advance(self):
        if not self._is_at_end():
            self.current += 1
        return self._previous()

    def _is_at_end(self):
        return self._peek().type == TokenType.EOF

    def _peek(self):
        return self.tokens[self.current]

    def _previous(self):
        return self.tokens[self.current - 1]

    def _error(self, token, message):
        location = "at end" if token.type == TokenType.EOF else f"at '{token.lexeme}'"
        return ParseError(f"[line {token.line}, column {token.column}] Parse error {location}: {message}")

    def _synchronize(self):
        if not self._is_at_end():
            self._advance()
        while not self._is_at_end():
            if self._previous().type == TokenType.SEMICOLON:
                return
            if self._peek().type in (TokenType.FUNCTION, TokenType.LET, TokenType.IF,
                                     TokenType.WHILE, TokenType.PRINT, TokenType.RETURN):
                return
            self._advance()
