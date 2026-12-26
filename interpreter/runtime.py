"""Tree-walking interpreter for MiniLang."""
from __future__ import annotations

from dataclasses import dataclass

from .ast_nodes import (
    Assignment, Binary, Block, Call, ExpressionStatement, FunctionDeclaration,
    IfStatement, LetStatement, Literal, Logical, PrintStatement, Program,
    ReturnStatement, Unary, Variable, WhileStatement,
)
from .environment import Environment, RuntimeError_


@dataclass
class UserFunction:
    declaration: FunctionDeclaration
    closure: Environment

    def call(self, interpreter, arguments):
        # Each call receives a fresh environment; evaluated argument values are
        # bound to parameters, implementing call-by-value parameter passing.
        environment = Environment(self.closure)
        for name, value in zip(self.declaration.parameters, arguments):
            environment.define(name, value)
        try:
            interpreter._execute_block(self.declaration.body.statements, environment)
        except _ReturnSignal as signal:
            return signal.value
        return None

    @property
    def arity(self):
        return len(self.declaration.parameters)


class _ReturnSignal(Exception):
    def __init__(self, value):
        self.value = value


class Interpreter:
    def __init__(self, output=None):
        self.globals = Environment()
        self.environment = self.globals
        self.output = output if output is not None else print

    def interpret(self, program: Program):
        try:
            for statement in program.statements:
                self._execute(statement)
        except _ReturnSignal:
            raise RuntimeError_("Cannot return from top-level code.")
        except RuntimeError_:
            raise

    def _execute(self, statement):
        if isinstance(statement, LetStatement):
            self.environment.define(statement.name, self._evaluate(statement.initializer))
        elif isinstance(statement, Assignment):
            self.environment.assign(statement.name, self._evaluate(statement.value))
        elif isinstance(statement, PrintStatement):
            self.output(self._stringify(self._evaluate(statement.expression)))
        elif isinstance(statement, ExpressionStatement):
            self._evaluate(statement.expression)
        elif isinstance(statement, Block):
            self._execute_block(statement.statements, Environment(self.environment))
        elif isinstance(statement, IfStatement):
            if self._is_truthy(self._evaluate(statement.condition)):
                self._execute(statement.then_branch)
            elif statement.else_branch is not None:
                self._execute(statement.else_branch)
        elif isinstance(statement, WhileStatement):
            while self._is_truthy(self._evaluate(statement.condition)):
                self._execute(statement.body)
        elif isinstance(statement, FunctionDeclaration):
            # The closure points to the defining environment, enabling lexical
            # scope and recursive calls after the function is bound by name.
            self.environment.define(statement.name, UserFunction(statement, self.environment))
        elif isinstance(statement, ReturnStatement):
            raise _ReturnSignal(None if statement.value is None else self._evaluate(statement.value))
        else:
            raise RuntimeError_(f"Unsupported statement: {type(statement).__name__}.")

    def _execute_block(self, statements, environment):
        previous = self.environment
        try:
            self.environment = environment
            for statement in statements:
                self._execute(statement)
        finally:
            self.environment = previous

    def _evaluate(self, expression):
        if isinstance(expression, Literal):
            return expression.value
        if isinstance(expression, Variable):
            return self.environment.get(expression.name)
        if isinstance(expression, Unary):
            right = self._evaluate(expression.right)
            if expression.operator in ("!", "not", "NOT"):
                return not self._is_truthy(right)
            if expression.operator == "-":
                self._require_number(right, expression.operator)
                return -right
        if isinstance(expression, Logical):
            left = self._evaluate(expression.left)
            if expression.operator in ("or", "OR", "||"):
                return left if self._is_truthy(left) else self._evaluate(expression.right)
            if expression.operator in ("and", "AND", "&&"):
                return self._evaluate(expression.right) if self._is_truthy(left) else left
        if isinstance(expression, Binary):
            left = self._evaluate(expression.left)
            right = self._evaluate(expression.right)
            operator = expression.operator
            if operator == "+":
                if type(left) is type(right) and type(left) in (int, str):
                    return left + right
                raise RuntimeError_("Operator '+' requires two integers or two strings.")
            if operator in ("-", "*", "/"):
                self._require_number(left, operator)
                self._require_number(right, operator)
                if operator == "-":
                    return left - right
                if operator == "*":
                    return left * right
                if right == 0:
                    raise RuntimeError_("Division by zero.")
                return left / right
            if operator in ("==", "!="):
                return (left == right) if operator == "==" else (left != right)
            if operator in (">", ">=", "<", "<="):
                self._require_number(left, operator)
                self._require_number(right, operator)
                return {">": left > right, ">=": left >= right,
                        "<": left < right, "<=": left <= right}[operator]
        if isinstance(expression, Call):
            # Give the assignment's required undefined-function error rather
            # than exposing the environment's more general undefined-variable error.
            if isinstance(expression.callee, Variable):
                try:
                    callee = self.environment.get(expression.callee.name)
                except RuntimeError_:
                    raise RuntimeError_(f"Undefined function '{expression.callee.name}'.") from None
            else:
                callee = self._evaluate(expression.callee)
            arguments = [self._evaluate(argument) for argument in expression.arguments]
            if not isinstance(callee, UserFunction):
                raise RuntimeError_("Only functions can be called.")
            if len(arguments) != callee.arity:
                raise RuntimeError_(f"Expected {callee.arity} arguments but got {len(arguments)}.")
            return callee.call(self, arguments)
        raise RuntimeError_(f"Unsupported expression: {type(expression).__name__}.")

    @staticmethod
    def _require_number(value, operator):
        if type(value) not in (int, float):
            raise RuntimeError_(f"Operator '{operator}' requires numeric operands.")

    @staticmethod
    def _is_truthy(value):
        return value is not False and value is not None

    @staticmethod
    def _stringify(value):
        if value is None:
            return "nil"
        if value is True:
            return "true"
        if value is False:
            return "false"
        return str(value)
