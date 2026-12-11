from lexer.lexer import Lexer
from parser.parser import Parser
from poetree_error import PoetreeError
from runtime.poem import Poem
from runtime.environment import Environment
import sys

# Read the PoeTree filename from the command line
filename = sys.argv[1]

# Open and read the PoeTree program
with open(filename, "r", encoding="utf-8") as file:
    source = file.read()

# Run the lexer
tokens = Lexer(source).tokenize()

# Run the parser
parser = Parser(tokens)
tree = parser.parse()

# Create the poem environment
poem = Poem()

environment = Environment(
    poem=poem
)

# Execute the program
try:
    tree.evaluate(environment)
except PoetreeError as e:
    print(e)




"""
main.py

Entry point for the Poetree interpreter.


import sys

from lexer.lexer import Lexer
from parser.parser import Parser
from runtime.environment import Environment
from runtime.poem import Poem
from poetree_error import PoetreeError


def main():

    if len(sys.argv) != 2:
        print("Usage: python main.py <source-file>")
        return

    filename = sys.argv[1]

    try:

        with open(filename, "r", encoding="utf-8") as source_file:
            source = source_file.read()

        lexer = Lexer(source)
        tokens = lexer.tokenize()

        parser = Parser(tokens)
        ast = parser.parse()

        poem = Poem()

        environment = Environment(
            poem=poem
        )

        ast.evaluate(environment)

    except PoetreeError as error:
        print(error)

    except FileNotFoundError:
        print(f"File not found: {filename}")


if __name__ == "__main__":
    main()

"""