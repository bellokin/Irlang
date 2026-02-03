from enum import Enum, auto

class TokenType(Enum):
    NUMBER = auto()
    IDENT = auto()
    STRING = auto()
    INPUT = auto()
    NEWLINE = auto()
    LBRACE = auto()  # {
    RBRACE = auto()  # }

    GT = auto()    # >
    LT = auto()    # <
    GE = auto()    # >=
    LE = auto()    # <=
    EQ = auto()    # ==
    NE = auto()    # !=
    IF = auto()       
    ELIF = auto()      
    ELSE = auto()      
    LET = auto()
    PRINT = auto()

    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    EQUAL = auto()

    LPAREN = auto()
    RPAREN = auto()

    EOF = auto()


class Token:
    def __init__(self, type_, value=None):
        self.type = type_
        self.value = value

    def __repr__(self):
        if self.value is not None:
            return f"{self.type.name}({self.value})"
        return f"{self.type.name}"
