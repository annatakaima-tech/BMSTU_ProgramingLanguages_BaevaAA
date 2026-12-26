def read_number(self) -> Token:
    line, col, start = self.line, self.col, self.pos

    def read_digits(digits):
        if self.peek() == "" or self.peek() not in digits:
            return False

        while True:
            while self.peek() != "" and self.peek() in digits:
                self.advance()

            if self.peek() == "_":
                if self.peek(1) == "" or self.peek(1) not in digits:
                    raise LexError("некорректный разделитель разрядов",
                                   self.line, self.col)
                self.advance()
            else:
                break

        return True

    if self.peek() == "0" and self.peek(1) in "xXbB":
        prefix = self.advance() + self.advance()

        if prefix.lower() == "0x":
            digits = "0123456789abcdefABCDEF"
        else:
            digits = "01"

        if not read_digits(digits):
            raise LexError(f"ожидаются цифры после {prefix!r}", line, col)

    else:
        read_digits("0123456789")

        if self.peek() == "." and self.peek(1).isdigit():
            self.advance()
            read_digits("0123456789")

        if self.peek() in "eE":
            self.advance()

            if self.peek() in "+-":
                self.advance()

            if not read_digits("0123456789"):
                raise LexError("ожидаются цифры в экспоненте",
                               self.line, self.col)

    lexeme = self.src[start:self.pos]
    kind = "FLOAT" if lexeme[:2].lower() not in ("0x", "0b") and any(c in ".eE" for c in lexeme) else "INT"

    return Token(kind, lexeme, line, col)