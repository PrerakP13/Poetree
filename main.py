from lexer.lexer import Lexer
from parser.parser import Parser
from runtime.poem import Poem
from runtime.environment import Environment

source = """
poem "Loop Test" {

   

    verse factorial(n) {
    when (n <= 1) {
        echo 1;
    }

    echo n * factorial(n - 1);
}

speak(factorial(0));

}


"""

tokens = Lexer(source).tokenize()
parser = Parser(tokens)

tree = parser.parse()


poem = Poem()

environment = Environment(
    poem=poem
)
try:
   tree.evaluate(environment)
except Exception as e:
    print(type(e).__name__)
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