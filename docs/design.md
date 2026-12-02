# Poetree Interpreter Design

## Overview

Poetree is implemented as a three-stage interpreter:

```text
Source File
    ↓
Lexer
    ↓
Parser
    ↓
Abstract Syntax Tree (AST)
    ↓
Interpreter
    ↓
Program Output
```

The implementation follows the Interpreter design pattern required by the project specification. Each grammar construct is represented by an AST node class that provides an evaluation method.

---

# Components

## Lexer

The lexer converts source code into a sequence of tokens.

Example:

```poetree
let x = 5;
speak x;
```

becomes:

```text
LET
IDENTIFIER(x)
EQUALS
INTEGER(5)
SEMICOLON

SPEAK
IDENTIFIER(x)
SEMICOLON

END_OF_FILE
```

The lexer ignores whitespace and comments.

---

## Parser

The parser is a hand-written recursive-descent parser based directly on the Poetree EBNF grammar.

Examples:

```ebnf
program = poem ;
```

maps to:

```python
parse_program()
```

and

```ebnf
ifStmt =
    "when",
    expression,
    block ;
```

maps to:

```python
parse_if_stmt()
```

The parser constructs an Abstract Syntax Tree (AST).

---

## Abstract Syntax Tree

The AST represents the structure of the Poetree program.

Example:

```poetree
let x = 5 + 3;
```

produces:

```text
VariableDeclNode
 ├─ x
 └─ AddNode
      ├─ IntegerNode(5)
      └─ IntegerNode(3)
```

Each node implements an evaluation method.

---

# Interpreter Pattern

All AST nodes inherit from a common base node.

```python
class Node:
    def evaluate(self, environment):
        pass
```

Each node evaluates itself using the supplied runtime environment.

---

# Runtime Environment

The environment stores:

- Variables
- Functions
- Current poem state
- Parent scope

Example:

```python
class Environment:

    def __init__(self, parent=None):
        self.parent = parent
        self.variables = {}
        self.functions = {}
        self.poem = None
```

Variable lookup first checks the current scope and then recursively checks enclosing scopes.

---

# Scope

Each function call creates a new environment whose parent is the caller's environment.

Example:

```poetree
let x = 5;

verse test() {
    let x = 10;
    speak x;
}

test();
speak x;
```

Output:

```text
10
5
```

Local variables do not overwrite variables from enclosing scopes.

---

# Functions and Recursion

Functions are declared using `verse`.

```poetree
verse square(n) {
    echo n * n;
}
```

Functions support:

- Parameters
- Return values
- Recursion
- Local scope

Example:

```poetree
verse factorial(n) {

    when n <= 1 {
        echo 1;
    }

    echo n * factorial(n - 1);
}
```

---

# Poem Object

The interpreter maintains a poem object during execution.

```python
class Poem:

    def __init__(self):
        self.title = ""
        self.form = "free"
        self.theme = None
        self.mood = "calm"
        self.stanzas = []
```

This object stores the poem that is being constructed by the program.

---

# Poetry Constructs

## Form

Supported forms:

- free
- haiku
- couplet
- limerick
- sonnet

The selected form is used by `check`.

---

## Theme

Stores poem metadata.

Example:

```poetree
theme nature;
```

---

## Mood

Controls the formatting used by `recite`.

Supported moods:

- calm
- loud
- quiet

Behavior:

| Mood | Output |
|--------|--------|
| calm | Original text |
| loud | Uppercase |
| quiet | Lowercase |

---

## Stanza

Creates a new stanza in the poem.

Example:

```poetree
stanza {
    line "Snow falls softly";
    line "Across the field";
}
```

---

## Line

Adds a line to the current stanza.

Example:

```poetree
line "Snow falls softly";
```

A runtime error occurs if a line is added outside a stanza.

---

## Recite

Prints the poem.

Example:

```poetree
recite;
```

Output includes:

- Title
- Theme (if present)
- Stanzas

---

## Check

Validates the poem against its declared form.

Example:

```poetree
check;
```

Possible output:

```text
This poem fits the haiku form.
```

or

```text
Line 2 has 6 syllables; a haiku needs 7.
```

---

# Built-in Functions

The following built-ins are implemented as predefined functions:

```text
length(s)
syllables(s)
rhymes(a, b)

lineCount()
wordCount()
lineAt(n)

fits()
```

Examples:

```poetree
length("winter")
```

returns:

```text
6
```

and:

```poetree
rhymes("night", "light")
```

returns:

```text
inspire
```

---

# Error Handling

The interpreter reports meaningful syntax and runtime errors.

Examples:

```text
Runtime Error:
Variable 'x' is not declared.
```

```text
Runtime Error:
Division by zero.
```

```text
Runtime Error:
Function factorial expects 1 argument but received 2.
```

```text
Syntax Error:
Expected ';' after statement.
```

Errors terminate interpretation without crashing the interpreter.
