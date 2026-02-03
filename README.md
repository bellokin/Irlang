 
# 🧠 Irlang

**Irlang** is a programming language designed to **blend readability with an enterprise perspective**. Being Python-originated, it has the potential to fit well for **embedded systems, web, and general-purpose applications** while keeping the syntax simple and approachable.

It supports:

* Variables (`let`)
* Math expressions (`+ - * /`)
* Comparison operators (`==, !=, <, >, <=, >=`)
* Printing output
* If / else if / else with `{}` braces
* A file runner
* A REPL (interactive shell)

This project is **educational**, yet oriented toward practical concepts.

---

## 🚀 Example Irlang Code

```irlang
let x = 5
let y = 10
print x + y * 2

if x > 10 {
    print "x is bigger than 10"
} else if x > 5 {
    print "x is bigger than 5"
} else {
    print "x is 5 or smaller"
}
```

Output:

```text
25
x is 5 or smaller
```

---

## 🧩 How Irlang Works (Big Picture)

```
You write code
   ↓
Lexer        → breaks text into tokens
   ↓
Parser       → understands grammar & structure
   ↓
AST          → tree that represents meaning
   ↓
Interpreter  → executes the code
   ↓
Output appears
```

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

Defines **all token types**, e.g., NUMBER, IDENT, LET, PLUS, GT, EQ, EOF, IF, ELSE, ELIF.

---

### `lexer.py`

Reads raw text **character by character** and turns it into tokens.

Supports:

* Arithmetic operators (`+ - * /`)
* Comparisons (`== != < > <= >=`)
* Braces for code blocks `{ }`
* Comments (`#`)

---

### `parser.py`

Converts tokens into an **AST (Abstract Syntax Tree)**.

Supports:

* Operator precedence
* `if / elif / else` with braces `{}`
* Expressions and assignments

---

### `ast_nodes.py`

Defines the **nodes used in the AST**:

* `Number(5)`
* `BinaryOp(left, op, right)`
* `Let(name, expr)`
* `Print(expr)`
* `If(condition, body, elifs, else_body)`

These nodes **represent meaning**, not execution.

---

### `interpreter.py`

Walks the AST and **executes it**:

* Stores variables
* Performs math and comparisons
* Handles `if / elif / else` blocks
* Prints output

---

### `main.py`

Entry point for running `.irl` files:

```bash
py src/main.py examples/test.irl
```

---

### `repl.py`

Interactive mode (Read–Eval–Print Loop):

```bash
py src/repl.py
```

Example:

```text
irlang> let x = 10
irlang> print x + 5
15
```

---

## ✅ Current Features

* Variables (`let`)
* Arithmetic (`+ - * /`)
* Comparison operators (`==, !=, <, >, <=, >=`)
* If / elif / else with `{}` braces
* Print statement
* Comments (`#`)
* REPL
* File execution

---

## 🎯 Why This Project Exists

For learning and experimentation:

* Understanding **how interpreters work internally**
* Exploring **AST creation and traversal**
* Writing a **small but structured programming language**
* Bridging readability with enterprise-style design

---

## 🛠️ Requirements

* Python 3.10+
* No external libraries

---

## 📌 Status

**Working MVP**
Lexer ✔ Parser ✔ Interpreter ✔
If / elif / else ✔ Comparison operators ✔

---

If you want, I can also **add a section showing exactly how someone can clone this repo and run `.irl` files directly from Git**, so they don’t need to install anything.

Do you want me to add that next?
