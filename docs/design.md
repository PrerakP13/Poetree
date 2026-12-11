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

# Non-Trivial Code Explanation

## Recursive-Descent Parser

The parser is implemented using recursive-descent parsing. Each grammar rule from the Poetree EBNF is translated into a corresponding parser method. Expression precedence is handled by splitting parsing into multiple levels, including logical operators, equality operators, comparison operators, arithmetic operators, unary operators, and primary expressions.

Example:

```python
def _term(self):

    left = self._factor()

    while self._current().type in (
        T.PLUS,
        T.MINUS
    ):

        op = self._advance()

        right = self._factor()

        left = BinaryOpNode(
            left,
            op,
            right
        )

    return left
```

This ensures that expressions such as:

```poetree
2 + 3 * 4
```

are parsed correctly according to operator precedence.

---

## Environment and Scope Resolution

The Environment class implements lexical scoping through chained environments.

```python
def lookup(self, name, line):

    env = self._owner(
        "variables",
        name
    )

    if env is None:
        raise PoetreeError(
            f"Variable '{name}' is not declared.",
            line
        )

    return env.variables[name]
```

A variable lookup searches the current scope and then recursively searches enclosing scopes. This mechanism supports nested blocks, functions, and recursion.

---

## Function Closures

When a verse is declared, a closure environment is stored with the function.

```python
environment.define_function(
    self.name,
    Verse(
        self.params,
        self.body,
        environment
    ),
    self.line
)
```

When the function is called, a child environment is created from the stored closure.

```python
local_scope = Environment(
    parent=function.closure
)
```

This allows functions to access variables that were visible when they were defined.

---

## Function Returns

Function returns are implemented using a custom exception.

```python
raise ReturnException(
    self.value.evaluate(environment)
)
```

The exception unwinds execution until it reaches the function call.

```python
try:

    function.body.evaluate(
        local_scope
    )

except ReturnException as result:

    return result.value
```

This eliminates the need to manually propagate return values through every AST node.

---

## Binary Expression Evaluation

A single BinaryOpNode class evaluates all arithmetic, comparison, and logical operators.

```python
if op == T.PLUS:

    if isinstance(left, str) or isinstance(right, str):
        return str(left) + str(right)

    return left + right
```

This implementation supports both integer addition and string concatenation while sharing the same AST node type.

---

## Character Indexing

Poetree supports string indexing using square brackets.

```poetree
text[2]
```

The parser recognizes indexing expressions within the postfix parsing stage.

```python
while self._check(T.LBRACKET):

    start = self._advance()

    index = self._expression()

    self._expect(
        T.RBRACKET,
        "Expected ']'"
    )

    value = CharAccessNode(
        value,
        index,
        start.line
    )
```

This allows indexing to be applied repeatedly and maintains correct operator precedence.

---

## Error Handling

All syntax and runtime errors are reported using the custom PoetreeError class.

```python
class PoetreeError(Exception):

    def __str__(self):
        return (
            f"Error on line "
            f"{self.line}: "
            f"{self.message}"
        )
```

This ensures users receive meaningful messages with source line numbers instead of Python tracebacks.

Example output:

```text
Error on line 12: Variable 'x' is not declared.
```

# Non-Trivial Algorithms and Data Structures

## Recursive-Descent Parsing

Poetree uses a recursive-descent parser to convert tokens into an Abstract Syntax Tree (AST). Each grammar rule in the EBNF is implemented as a parsing function. Operator precedence is enforced by organizing expression parsing into multiple levels.

Example hierarchy:

```text
logicalOr
    ↓
logicalAnd
    ↓
equality
    ↓
comparison
    ↓
term
    ↓
factor
    ↓
unary
    ↓
primary
```

This structure ensures that expressions such as:

```poetree
2 + 3 * 4
```

are parsed correctly as:

```text
      +
     / \
    2   *
       / \
      3   4
```

rather than:

```text
      *
     / \
    +   4
   / \
  2   3
```

This algorithm allows operator precedence and associativity to be handled naturally.

---

## Environment Chain Data Structure

Poetree implements scope using a linked chain of Environment objects.

```text
Global Environment
        ↑
Function Call 1
        ↑
Function Call 2
```

Each environment contains:

```python
variables
functions
parent
poem
```

Variable lookup searches the current environment and then recursively searches parent environments.

```python
x = lookup(current)
if not found:
    lookup(parent)
```

This structure supports nested scopes, local variables, and recursive function calls.

---

## Recursive Function Execution

Poetree supports recursion through function calls that create new environments.

Example:

```poetree
verse factorial(n) {

    when n <= 1 {
        echo 1;
    }

    echo n * factorial(n - 1);
}
```

Execution creates a chain of activation records:

```text
factorial(5)
    factorial(4)
        factorial(3)
            factorial(2)
                factorial(1)
```

Each call receives its own local scope, preventing variables from interfering with other calls.

---

## Function Returns Using Exceptions

Returning from a deeply nested function is implemented using a custom exception called `ReturnException`.

```python
raise ReturnException(value)
```

When an `echo` statement executes, the exception immediately exits the current function body.

```python
try:
    function.body.evaluate(...)
except ReturnException as result:
    return result.value
```

This avoids manually propagating return values through every AST node type.

---

## Abstract Syntax Tree (AST)

The parser produces an Abstract Syntax Tree representing the structure of the source program.

Example:

```poetree
let x = 5 + 3;
```

produces:

```text
VariableDeclNode
        |
    BinaryOpNode(+)
      /       \
Integer(5) Integer(3)
```

The AST allows parsing and execution to be separated. After parsing is complete, execution occurs through recursive evaluation of AST nodes.

---

## Character Indexing

Poetree supports string indexing using square brackets.

```poetree
text[2]
```

Character access is implemented using a `CharAccessNode`.

The node:

1. Evaluates the string expression.
2. Evaluates the index expression.
3. Verifies the index is within bounds.
4. Returns the requested character.

Example:

```poetree
"Hello"[1]
```

returns:

```text
e
```

Bounds checking prevents invalid memory access and provides meaningful runtime errors.

---

## Poem Storage Structure

The poem under construction is stored in a Poem object.

Stanzas are stored as a nested list:

```python
[
    [
        "line 1",
        "line 2"
    ],
    [
        "line 3"
    ]
]
```

This representation makes it easy to:

- Count lines
- Count words
- Retrieve lines by index
- Print stanzas with blank lines between them
- Perform form validation
