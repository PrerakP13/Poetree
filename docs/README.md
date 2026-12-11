# Poetree

Poetree is a domain-specific language (DSL) designed for writing, generating, and analyzing poetry. The language combines traditional programming language constructs such as variables, conditional statements, loops, functions, and recursion with poetry-oriented features such as stanzas, lines, themes, moods, and poem structure validation.

Poetree was developed as a course project for **CPSC 3740 – Domain-Specific Languages** at the **University of Lethbridge**.

---

# Features

## Core Language Features

- Integer, string, and boolean values
- Variables and assignment
- Arithmetic and logical operators
- Conditional statements (`when`, `otherwise`)
- Loops (`refrain while`)
- User-defined functions (`verse`)
- Return statements (`echo`)
- Recursion
- Scoped environments

## Poetry Features

- Poems with titles
- Themes
- Moods
- Stanzas
- Lines
- Poem recitation
- Poem validation
- Built-in poetry analysis functions

## Built-in Functions

- `length(s)`
- `syllables(s)`
- `rhymes(a, b)`
- `lineCount()`
- `wordCount()`
- `lineAt(n)`
- `fits()`

---

# Project Structure

```text
poetree/
│
├── README.md
├── AI_USE.md
├── Doxyfile
├── Makefile
│
├── main.py
│
├── lexer/
│   ├── lexer.py
│   ├── token.py
│   └── token_type.py
│
├── parser/
│   └── parser.py
│
├── runtime/
│   ├── environment.py
│   ├── poem.py
│   ├── values.py
│   └── return_exception.py
│
├── AST/
│   ├── node.py
│   │
│   ├── statements/
│   ├── expressions/
│   └── poetry/
│
├── Programs/
│   ├── hello_world.poetree
│   ├── odd_even.poetree
│   ├── factorial.poetree
│   ├── maximum_character.poetree
│   └── fascinating_number.poetree
│
├── tests/
│
└── docs/
    └── design.md
```

---

# Installation

## Prerequisites

- Python 3.13 or later
- Doxygen (optional, for documentation generation)

Verify Python installation:

```bash
python --version
```

---

# Running Poetree

Run a Poetree program:

```bash
python main.py Programs/hello_world.poetree
```

Example:

```bash
python main.py Programs/factorial.poetree
```

---

# Makefile Commands

Run predefined programs:

```bash
make hello_world
```

```bash
make odd_even
```

```bash
make factorial
```

```bash
make maximum_character
```

```bash
make fascinating_number
```

Generate documentation:

```bash
make docs
```

---

# Language Example

## Hello World

```poetree
poem "Hello World" {

    speak "Hello World";

}
```

Output:

```text
Hello World
```

---

## Odd or Even

```poetree
poem "Odd or Even" {

    let n = 7;

    when n % 2 == 0 {

        speak "Even";

    }
    otherwise {

        speak "Odd";

    }

}
```

Output:

```text
Odd
```

---

## Factorial

```poetree
poem "Factorial" {

    verse factorial(n) {

        when n <= 1 {

            echo 1;

        }

        echo n * factorial(n - 1);

    }

    speak factorial(5);

}
```

Output:

```text
120
```

---

# Design Overview

Poetree follows the Interpreter Design Pattern.

```text
Source File
    ↓
Lexer
    ↓
Parser
    ↓
Abstract Syntax Tree
    ↓
Interpreter
    ↓
Output
```

## Components

### Lexer

Converts source code into a sequence of tokens.

### Parser

Implements a recursive-descent parser based on the Poetree EBNF grammar.

### Abstract Syntax Tree

Represents the structure of a Poetree program.

### Runtime Environment

Stores:

- Variables
- Functions
- Scope information
- The active poem

### Interpreter

Evaluates AST nodes and executes Poetree programs.

---

# Error Handling

Poetree reports meaningful syntax and runtime errors with line numbers.

Example:

```text
Error on line 5: Variable 'x' is not declared.
```

Example:

```text
Error on line 8: Division by zero.
```

Example:

```text
Error on line 12: Function 'factorial' expects 1 argument but received 2.
```

---

# Documentation

Generate Doxygen documentation:

```bash
doxygen Doxyfile
```

Generated HTML files will be located in the configured output directory specified in the Doxyfile.

---

# Authors

- Prerak Patel
- Nathan
- Alec
- Surya

University of Lethbridge

CPSC 3740 – Domain-Specific Languages

Fall 2026

---

# License

This project was developed for educational purposes as part of a university course project.