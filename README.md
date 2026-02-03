You write code
   ↓
Lexer breaks it into words
   ↓
Parser understands grammar
   ↓
AST describes meaning
   ↓
Interpreter executes
   ↓
Output appears

 

# 🧠 Irlang

**Irlang** is a tiny interpreted programming language written in **Python**, built from scratch for learning how programming languages work internally.

It supports:

* Variables (`let`)
* Math expressions
* Printing output
* A file runner
* A REPL (interactive shell)

This project is **educational**, not production-ready.

---

## 🚀 Example Irlang Code

```irlang
let x = 5
let y = 10
print x + y * 2
```

Output:

```text
25
```

---

## 🧩 How Irlang Works (Big Picture)

Irlang runs your code in **four steps**:

```
Source Code (.irl)
   ↓
Lexer        → breaks text into tokens
   ↓
Parser       → understands grammar & structure
   ↓
AST          → tree that represents meaning
   ↓
Interpreter  → executes the code
```

Each step lives in its own file.

---

## 📁 Project Structure

```text
irlang/
├─ src/
│  ├─ tokens.py        # defines token types (NUMBER, LET, PLUS, etc)
│  ├─ lexer.py         # converts raw text into tokens
│  ├─ parser.py        # converts tokens into an AST
│  ├─ ast_nodes.py     # defines AST node classes
│  ├─ interpreter.py  # executes the AST
│  ├─ main.py          # runs .irl files
│  └─ repl.py          # interactive REPL (irlang>)
├─ examples/
│  └─ test.irl
└─ README.md
```

---

## 📄 File-by-File Explanation (Simple)

### `tokens.py`

Defines **what kinds of things exist** in the language.

Examples:

* NUMBER
* IDENT
* LET
* PLUS
* EOF

Think of this as the **dictionary** of Irlang.

---

### `lexer.py`

Reads raw text **character by character** and turns it into tokens.

Example:

```text
let x = 5 + 3
```

Becomes:

```text
LET IDENT(x) EQUAL NUMBER(5) PLUS NUMBER(3)
```

The lexer does **not** understand meaning — only patterns.

---

### `parser.py`

Takes tokens and understands **grammar and structure**.

It builds an **AST (Abstract Syntax Tree)** that represents what the code *means*.

Example:

```text
x + 5 * 2
```

Becomes:

```
BinaryOp
 ├─ x
 └─ (5 * 2)
```

---

### `ast_nodes.py`

Defines the **shapes of meaning** used by the parser.

Examples:

* `Number(5)`
* `BinaryOp(left, op, right)`
* `Let(name, expr)`
* `Print(expr)`

These nodes **do nothing by themselves**.

---

### `interpreter.py`

Walks through the AST and **executes it**.

Responsibilities:

* Stores variables
* Performs math
* Prints output
* Throws runtime errors

This is where the program actually *runs*.

---

### `main.py`

The **entry point** for running `.irl` files.

It connects everything:

1. Reads file
2. Runs lexer
3. Runs parser
4. Runs interpreter

Run with:

```bash
python src/main.py examples/test.irl
```

---

### `repl.py`

Interactive mode (Read–Eval–Print Loop).

Run with:

```bash
python src/repl.py
```

Example:

```text
irlang> let x = 10
irlang> print x + 5
15
```

---

## 🧠 Language Grammar (Simplified)

```text
statement  → letStmt | printStmt | expression
letStmt    → "let" IDENT "=" expression
printStmt  → "print" expression

expression → term ((+ | -) term)*
term       → factor ((* | /) factor)*
factor     → NUMBER | IDENT | "(" expression ")"
```

---

## ✅ Current Features

* Variables (`let`)
* Arithmetic (`+ - * /`)
* Operator precedence
* Print statement
* Comments (`#`)
* REPL
* File execution

---

## ❌ Not Yet Supported

* Strings
* If statements
* Loops
* Functions
* Types

(These are planned.)

---

## 🎯 Why This Project Exists

This project is for:

* Understanding how Python works internally
* Learning interpreters & compilers
* Demystifying programming languages
* Flexing small-brain-to-big-brain growth 😤

---

## 🛠️ Requirements

* Python 3.10+
* No external libraries

---

## 📌 Status

**Working MVP**
Lexer ✔ Parser ✔ Interpreter ✔

---

If you want, next we can:

* Add strings
* Add `if`
* Visualize the AST
* Turn `irlang` into a global CLI command

Just say the word 👊
