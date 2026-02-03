import sys
from lexer import Lexer
from parser import Parser
from interpreter import Interpreter

with open(sys.argv[1]) as f:
    code = f.read()

lexer = Lexer(code)
tokens = lexer.tokenize()

parser = Parser(tokens)
ast = parser.parse()

interpreter = Interpreter()
for stmt in ast:
    interpreter.eval(stmt)
