from dataclasses import dataclass


@dataclass
class Number:
    value: int | float


@dataclass
class String:
    value: str


@dataclass
class Variable:
    name: str


@dataclass
class UnaryOp:
    op: str
    operand: object


@dataclass
class BinOp:
    left: object
    op: str
    right: object


@dataclass
class Declaration:
    name: str
    type: str
    value: object = None


@dataclass
class Assign:
    name: str
    op: str
    value: object


@dataclass
class Print:
    values: list


@dataclass
class If:
    condition: object
    body: list
    else_body: list = None


@dataclass
class While:
    condition: object
    body: list


@dataclass
class Return:
    value: object = None


@dataclass
class Block:
    statements: list


@dataclass
class Program:
    name: str
    statements: list