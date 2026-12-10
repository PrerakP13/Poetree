"""!
@file main.py
@brief Runs a PoeTree program.

python main.py              runs the PROGRAM string below (for testing)
python main.py file.poem    runs a program file
"""

import sys
import threading

from lexer.lexer import Lexer
from parser.parser import Parser
from poetree_error import PoetreeError
from runtime.environment import Environment
from runtime.poem import Poem


PROGRAM = """
poem "Division by Zero" {
  verse divide(a, b) {
    echo a / b;
  }

  speak divide(1, 0);
}
"""


def run(source):
    """!
    @brief Lexes, parses and evaluates one program.
    @param source The program's text.
    @throws PoetreeError for any syntax or run-time error.
    """
    tokens = Lexer(source).tokenize()
    tree = Parser(tokens).parse()
    tree.evaluate(Environment(poem=Poem()))


def main():
    """!
    @brief Runs the file named on the command line, or PROGRAM if none,
    turning PoeTree errors into a one-line message.
    @return The exit code: 0 on success, 1 on an error.
    """
    if len(sys.argv) > 1:
        try:
            with open(sys.argv[1], encoding="utf-8") as file:
                source = file.read()
        except OSError as error:
            print(f"Error: can't read {sys.argv[1]} ({error.strerror})",
                  file=sys.stderr)
            return 1
    else:
        source = PROGRAM
    try:
        run(source)
    except PoetreeError as error:
        print(error, file=sys.stderr)
        return 1
    except RecursionError:
        print("Error: too much recursion (a verse called itself too many "
              "times)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Deep recursion needs more Python frames than the default, and a
    # bigger thread stack so those frames fit (on Windows too).
    sys.setrecursionlimit(20000)
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)  # print numbers of any length
    try:
        threading.stack_size(256 * 1024 * 1024)
    except (ValueError, RuntimeError):
        pass  # keep the default stack if this system won't allow it
    result = []
    worker = threading.Thread(target=lambda: result.append(main()))
    worker.start()
    worker.join()
    sys.exit(result[0] if result else 1)