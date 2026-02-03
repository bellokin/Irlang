class Number:
    def __init__(self, value):
        self.value = value

class Input:
    def __init__(self):
        pass

class String:
    def __init__(self, value):
        self.value = value


class BinaryOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Var:
    def __init__(self, name):
        self.name = name


class Let:
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr


class Print:
    def __init__(self, expr):
        self.expr = expr
        
class If:
    def __init__(self, condition, body, elifs=None, else_body=None):
        self.condition = condition
        self.body = body
        self.elifs = elifs or []
        self.else_body = else_body or []
