import re
from collections import namedtuple
from pathlib import Path

Token = namedtuple("Token", "type value line col")


class LexError(Exception):
    def __init__(self, message, line, col):
        super().__init__(f"[{line}:{col}] {message}")


path = Path(__file__).parent.parent / "laboratorywork_10" / "10_01.py"
lab10 = {"Token": Token, "LexError": LexError}
exec(path.read_text(encoding="utf-8"), lab10)


class Lexer:
    read_number = lab10["read_number"]

    def __init__(self, src):
        self.src, self.pos, self.line, self.col = src, 0, 1, 1

    def peek(self, offset=0):
        return self.src[self.pos + offset:self.pos + offset + 1]

    def advance(self):
        ch = self.src[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line, self.col = self.line + 1, 1
        else:
            self.col += 1
        return ch

    def tokenize(self):
        rules = [
            ("SKIP", r"\s+|#.*|//.*|/\*[\s\S]*?\*/"),
            ("BAD", r"/\*"),
            ("ID", r"[^\W\d]\w*"),
            ("STR", r'"(?:[^"\\\n]|\\[nt"\\])*"'),
            ("OP", r"==|!=|<=|>=|\+=|-=|&&|\|\||\+\+|[-+*/%=<>!]"),
            ("SEP", r"[(){}\[\],;.:]"),
            ("BAD", r"."),
        ]
        tokens = []
        while self.pos < len(self.src):
            if self.peek().isdigit():
                tokens.append(self.read_number())
                continue
            for kind, rule in rules:
                m = re.compile(rule).match(self.src, self.pos)
                if m:
                    break
            if kind == "BAD":
                raise LexError(f"недопустимый символ {m[0]!r}", self.line, self.col)
            value = m[0][1:-1] if kind == "STR" else m[0]
            if kind != "SKIP":
                tokens.append(Token(kind, value, self.line, self.col))
            while self.pos < m.end():
                self.advance()
        return tokens


def tokenize(src):
    return Lexer(src).tokenize()
