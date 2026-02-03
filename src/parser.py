from tokens import TokenType
from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current = tokens[0]

    def advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current = self.tokens[self.pos]

    def eat(self, token_type):
        if self.current.type == token_type:
            self.advance()
        else:
            raise Exception(f"Expected {token_type}, got {self.current.type}")

    def parse(self):
        statements = []
        while self.current.type != TokenType.EOF:
            stmt = self.statement()
            statements.append(stmt)
        return statements

    def statement(self):
        if self.current.type == TokenType.LET:
            return self.let_statement()
        if self.current.type == TokenType.PRINT:
            return self.print_statement()
        if self.current.type == TokenType.IF:
            return self.if_statement()
        return self.expression()


    def let_statement(self):
        self.eat(TokenType.LET)
        name = self.current.value
        self.eat(TokenType.IDENT)
        self.eat(TokenType.EQUAL)
        expr = self.expression()
        return Let(name, expr)

    def print_statement(self):
        self.eat(TokenType.PRINT)
        expr = self.expression()
        return Print(expr)

    def expression(self):
        node = self.term()

        while self.current.type in (TokenType.PLUS, TokenType.MINUS):
            op = self.current.type
            self.advance()
            node = BinaryOp(node, op, self.term())

        return node

    def term(self):
        node = self.factor()

        while self.current.type in (TokenType.STAR, TokenType.SLASH):
            op = self.current.type
            self.advance()
            node = BinaryOp(node, op, self.factor())

        return node

    def factor(self):
        token = self.current

        # Number
        if token.type == TokenType.NUMBER:
            self.advance()
            return Number(token.value)

        # String
        if token.type == TokenType.STRING:
            self.advance()
            return String(token.value)

        # Input()
        if token.type == TokenType.INPUT:
            self.advance()
            self.eat(TokenType.LPAREN)
            self.eat(TokenType.RPAREN)
            return Input()

        # Variable
        if token.type == TokenType.IDENT:
            self.advance()
            return Var(token.value)

        # Parentheses
        if token.type == TokenType.LPAREN:
            self.advance()
            expr = self.expression()
            self.eat(TokenType.RPAREN)
            return expr

        raise Exception(f"Invalid syntax at token {token.type} with value {getattr(token, 'value', None)}")

   
    
    def block(self):
        statements = []
        if self.current.type == TokenType.LBRACE:
            self.eat(TokenType.LBRACE)
            while self.current.type != TokenType.RBRACE:
                statements.append(self.statement())
            self.eat(TokenType.RBRACE)
        else:
            statements.append(self.statement())
        return statements
    
    def expression(self):
        node = self.comparison()

        while self.current.type in (TokenType.PLUS, TokenType.MINUS):
            op = self.current.type
            self.advance()
            node = BinaryOp(node, op, self.comparison())

        return node

    def comparison(self):
        node = self.term()

        while self.current.type in (TokenType.GT, TokenType.LT, TokenType.GE, TokenType.LE, TokenType.EQ, TokenType.NE):
            op = self.current.type
            self.advance()
            node = BinaryOp(node, op, self.term())

        return node
    
    def if_statement(self):
        self.eat(TokenType.IF)
        condition = self.expression()
        body = self.block()   

        # elifs
        elifs = []
        while self.current.type == TokenType.ELIF:
            self.eat(TokenType.ELIF)
            elif_cond = self.expression()
            elif_body = self.block()
            elifs.append((elif_cond, elif_body))

        # else
        else_body = []
        if self.current.type == TokenType.ELSE:
            self.eat(TokenType.ELSE)
            else_body = self.block()

        return If(condition, body, elifs, else_body)
