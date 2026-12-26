"""Abstract syntax tree node definitions for MiniLang."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Program:
    statements: list[Any]


@dataclass(frozen=True)
class Block:
    statements: list[Any]


@dataclass(frozen=True)
class LetStatement:
    name: str
    initializer: Any


@dataclass(frozen=True)
class Assignment:
    name: str
    value: Any


@dataclass(frozen=True)
class PrintStatement:
    expression: Any


@dataclass(frozen=True)
class ExpressionStatement:
    expression: Any


@dataclass(frozen=True)
class IfStatement:
    condition: Any
    then_branch: Any
    else_branch: Any | None = None


@dataclass(frozen=True)
class WhileStatement:
    condition: Any
    body: Any


@dataclass(frozen=True)
class FunctionDeclaration:
    name: str
    parameters: list[str]
    body: Block


@dataclass(frozen=True)
class ReturnStatement:
    value: Any | None = None


@dataclass(frozen=True)
class Literal:
    value: Any


@dataclass(frozen=True)
class Variable:
    name: str


@dataclass(frozen=True)
class Unary:
    operator: str
    right: Any


@dataclass(frozen=True)
class Binary:
    left: Any
    operator: str
    right: Any


@dataclass(frozen=True)
class Logical:
    left: Any
    operator: str
    right: Any


@dataclass(frozen=True)
class Call:
    callee: Any
    arguments: list[Any]
