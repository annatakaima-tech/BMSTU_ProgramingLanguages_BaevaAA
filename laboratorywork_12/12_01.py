from ast_nodes import *


class ParseError(Exception):
    pass


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def value(self):
        token = self.current()
        return token.value if token else None

    def type(self):
        token = self.current()
        return token.type if token else None

    def advance(self):
        token = self.current()
        if token:
            self.pos += 1
        return token

    def match(self, value):
        if self.value() == value:
            self.advance()
            return True
        return False

    def expect(self, value):
        if not self.match(value):
            token = self.current()
            if token:
                raise ParseError(
                    f"[{token.line}:{token.col}] Ожидалось '{value}'"
                )
            raise ParseError(f"Ожидалось '{value}'")

    def expect_type(self, token_type):
        if self.type() != token_type:
            token = self.current()
            if token:
                raise ParseError(
                    f"[{token.line}:{token.col}] Ожидался токен {token_type}"
                )
            raise ParseError(f"Ожидался токен {token_type}")
        return self.advance()

    def parse_program(self):
        self.expect("программа")
        name = self.expect_type("ID").value
        self.expect("{")
        statements = self.parse_statements()
        self.expect("}")
        self.expect("конец")

        if self.current() is not None:
            raise ParseError("Лишние токены после конца программы")

        return Program(name, statements)

    def parse_statements(self):
        statements = []

        while self.current() is not None and self.value() != "}":
            statements.append(self.parse_statement())

        return statements

    def parse_statement(self):
        value = self.value()

        if value == "если":
            return self.parse_if()

        if value == "пока":
            return self.parse_while()

        if value == "печать":
            return self.parse_print()

        if value == "возврат":
            return self.parse_return()

        if value == "{":
            self.advance()
            statements = self.parse_statements()
            self.expect("}")
            return Block(statements)

        if self.type() == "ID":
            name = self.advance().value

            if self.match(":"):
                return self.parse_declaration(name)

            if self.value() in ("=", "+=", "-="):
                op = self.advance().value
                expression = self.parse_expression()
                self.expect(";")
                return Assign(name, op, expression)

            raise ParseError("Ожидалось ':' или операция присваивания")

        raise ParseError("Неизвестный оператор")

    def parse_declaration(self, name):
        token = self.advance()

        if token.value not in (
                "целое", "цел", "вещ", "вещественное", "строка"
        ):
            raise ParseError("Неизвестный тип переменной")

        value = None

        if self.match("="):
            value = self.parse_expression()

        self.expect(";")
        return Declaration(name, token.value, value)

    def parse_if(self):
        self.expect("если")
        condition = self.parse_expression()

        self.expect("{")
        body = self.parse_statements()
        self.expect("}")

        else_body = None

        if self.match("иначе"):
            self.expect("{")
            else_body = self.parse_statements()
            self.expect("}")

        return If(condition, body, else_body)

    def parse_while(self):
        self.expect("пока")
        condition = self.parse_expression()

        self.expect("{")
        body = self.parse_statements()
        self.expect("}")

        return While(condition, body)

    def parse_print(self):
        self.expect("печать")
        values = []

        if self.match("("):
            if self.value() != ")":
                values = self.parse_expression_list()
            self.expect(")")

        self.expect(";")
        return Print(values)

    def parse_return(self):
        self.expect("возврат")
        value = None

        if self.value() != ";":
            value = self.parse_expression()

        self.expect(";")
        return Return(value)

    def parse_expression_list(self):
        values = [self.parse_expression()]

        while self.match(","):
            values.append(self.parse_expression())

        return values

    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):
        left = self.parse_and()

        while self.match("||"):
            op = "||"
            right = self.parse_and()
            left = BinOp(left, op, right)

        return left

    def parse_and(self):
        left = self.parse_comparison()

        while self.match("&&"):
            op = "&&"
            right = self.parse_comparison()
            left = BinOp(left, op, right)

        return left

    def parse_comparison(self):
        left = self.parse_sum()

        while self.value() in ("==", "!=", "<", ">", "<=", ">="):
            op = self.advance().value
            right = self.parse_sum()
            left = BinOp(left, op, right)

        return left

    def parse_sum(self):
        left = self.parse_term()

        while self.value() in ("+", "-"):
            op = self.advance().value
            right = self.parse_term()
            left = BinOp(left, op, right)

        return left

    def parse_term(self):
        left = self.parse_unary()

        while self.value() in ("*", "/", "%"):
            op = self.advance().value
            right = self.parse_unary()
            left = BinOp(left, op, right)

        return left

    def parse_unary(self):
        if self.value() in ("!", "-", "+", "not"):
            op = self.advance().value
            return UnaryOp(op, self.parse_unary())

        return self.parse_primary()

    def parse_primary(self):
        token = self.current()

        if token is None:
            raise ParseError("Ожидалось выражение")

        if token.type in ("INT", "FLOAT"):
            self.advance()
            return Number(token.value)

        if token.type == "STR":
            self.advance()
            return String(token.value)

        if token.type == "ID":
            self.advance()
            return Variable(token.value)

        if self.match("("):
            expression = self.parse_expression()
            self.expect(")")
            return expression

        raise ParseError(
            f"[{token.line}:{token.col}] Некорректное выражение"
        )

if __name__ == "__main__":
    from pathlib import Path
    from pprint import pprint
    from lexer import tokenize, LexError
    source = Path(__file__).with_name("test.src").read_text(encoding="utf-8")
    try:
        pprint(Parser(tokenize(source)).parse_program(), width=40)
    except (LexError, ParseError) as e:
        print(e)
