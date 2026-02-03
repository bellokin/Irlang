from tokens import Token, TokenType

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current = text[0] if text else None

    def advance(self):
        self.pos += 1
        self.current = self.text[self.pos] if self.pos < len(self.text) else None

    def skip_whitespace(self):
        while self.current and self.current.isspace():
            self.advance()

    def number(self):
        value = ""
        while self.current and (self.current.isdigit() or self.current == "."):
            value += self.current
            self.advance()
        return Token(TokenType.NUMBER, float(value))

    def string(self):
        self.advance()  # skip opening quote
        value = ""
        while self.current and self.current != '"':
            value += self.current
            self.advance()

        if self.current != '"':
            raise Exception("Unterminated string")
        self.advance()  # skip closing quote
        return Token(TokenType.STRING, value)

    def identifier(self):
        value = ""
        while self.current and (self.current.isalnum() or self.current == "_"):
            value += self.current
            self.advance()

        if value == "let":
            return Token(TokenType.LET)
        if value == "print":
            return Token(TokenType.PRINT)
        if value == "input":
            return Token(TokenType.INPUT)
        if value == "if":
            return Token(TokenType.IF)
        if value == "else":
            return Token(TokenType.ELSE)
        if value == "elif":
            return Token(TokenType.ELIF)

        return Token(TokenType.IDENT, value)

    def tokenize(self):
        tokens_list = []

        while self.current is not None:
            if self.current.isspace():
                self.skip_whitespace()
                continue

            if self.current == '"':
                tokens_list.append(self.string())
                continue

            if self.current == "#":
                while self.current and self.current != "\n":
                    self.advance()
                continue

            if self.current.isdigit():
                tokens_list.append(self.number())
                continue

            if self.current.isalpha() or self.current == "_":
                tokens_list.append(self.identifier())
                continue

            # comparison operators
            if self.current == ">":
                self.advance()
                if self.current == "=":
                    self.advance()
                    tokens_list.append(Token(TokenType.GE))
                else:
                    tokens_list.append(Token(TokenType.GT))
                continue

            if self.current == "<":
                self.advance()
                if self.current == "=":
                    self.advance()
                    tokens_list.append(Token(TokenType.LE))
                else:
                    tokens_list.append(Token(TokenType.LT))
                continue

            if self.current == "=":
                self.advance()
                if self.current == "=":
                    self.advance()
                    tokens_list.append(Token(TokenType.EQ))
                else:
                    tokens_list.append(Token(TokenType.EQUAL))
                continue

            if self.current == "!":
                self.advance()
                if self.current == "=":
                    self.advance()
                    tokens_list.append(Token(TokenType.NE))
                    continue
                else:
                    raise Exception(f"Unexpected character: !")

            # single-character operators
            match self.current:
                case "+":
                    tokens_list.append(Token(TokenType.PLUS))
                case "-":
                    tokens_list.append(Token(TokenType.MINUS))
                case "*":
                    tokens_list.append(Token(TokenType.STAR))
                case "/":
                    tokens_list.append(Token(TokenType.SLASH))
                case "(":
                    tokens_list.append(Token(TokenType.LPAREN))
                case ")":
                    tokens_list.append(Token(TokenType.RPAREN))
                case "{":
                    tokens_list.append(Token(TokenType.LBRACE))
                case "}":
                    tokens_list.append(Token(TokenType.RBRACE))
                case _:
                    raise Exception(f"Unexpected character: {self.current}")

            self.advance()

        tokens_list.append(Token(TokenType.EOF))
        return tokens_list
