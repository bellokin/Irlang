from lexer import Lexer

print("Irlang REPL — type 'exit' to quit")

while True:
    line = input("irlang> ")
    if line == "exit":
        break

    try:
        lexer = Lexer(line)
        print(lexer.tokenize())
    except Exception as e:
        print("Error:", e)
