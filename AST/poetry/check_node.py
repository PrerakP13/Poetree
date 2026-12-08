from dataclasses import dataclass

from AST.node import Node
from runtime.poetry import problems


@dataclass
class CheckNode(Node):
    line: int

    def evaluate(self, environment):
        poem = environment.poem
        if poem.form in (None, "free"):
            print("Free verse: there are no form rules to check.")
            return
        found = problems(poem)
        if not found:
            print(f"This poem fits the {poem.form} form.")
        for message in found:
            print(message)