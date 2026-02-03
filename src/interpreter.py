from tokens import TokenType
from ast_nodes import Input, Number, String, BinaryOp, Var, Let, Print, If

class Interpreter:
    def __init__(self):
        self.env = {}

    def eval(self, node):
        # Number node
        if isinstance(node, Number):
            return node.value

        # String node
        if isinstance(node, String):
            return node.value
        
        if isinstance(node, Input):
            return input()  

        # Variable
        if isinstance(node, Var):
            if node.name not in self.env:
                raise Exception(f"Undefined variable '{node.name}'")
            return self.env[node.name]

        # Binary operation
        if isinstance(node, BinaryOp):
            left = self.eval(node.left)
            right = self.eval(node.right)

            if node.op == TokenType.PLUS:
                # allow number + number OR string + string OR number + string
                return str(left) + str(right) if isinstance(left, str) or isinstance(right, str) else left + right
            if node.op == TokenType.MINUS:
                return left - right
            if node.op == TokenType.STAR:
                return left * right
            if node.op == TokenType.SLASH:
                return left / right
            if node.op == TokenType.GT:
                return left > right
            if node.op == TokenType.LT:
                return left < right
            if node.op == TokenType.GE:
                return left >= right
            if node.op == TokenType.LE:
                return left <= right
            if node.op == TokenType.EQ:
                return left == right
            if node.op == TokenType.NE:
                return left != right

        # Variable assignment
        if isinstance(node, Let):
            value = self.eval(node.expr)
            self.env[node.name] = value
            return value
        
        # If statement
        if isinstance(node, If):
            if self.eval(node.condition):
                for stmt in node.body:
                    self.eval(stmt)
            else:
                executed = False
                for cond, body in node.elifs:
                    if self.eval(cond):
                        for stmt in body:
                            self.eval(stmt)
                        executed = True
                        break
                if not executed and node.else_body:
                    for stmt in node.else_body:
                        self.eval(stmt)
            return None

        # Print statement
        if isinstance(node, Print):
            value = self.eval(node.expr)
            print(value)
            return value

        raise Exception(f"Unknown AST node: {type(node).__name__}")