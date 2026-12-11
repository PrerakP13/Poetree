from dataclasses import dataclass

from AST.node import Node
from poetree_error import PoetreeError

# Built-ins have their own nodes; a verse may not take one of their names.
BUILTIN_NAMES = ("length", "syllables", "rhymes", "lineCount", "wordCount",
                 "lineAt", "fits")

##
# @brief Represents a verse declaration.
#
# Stores a user-defined function in the
# current environment.
#
@dataclass
class Verse:
    params: list  # parameter names
    body: Node    # BlockNode
    closure: object  # the Environment the verse was declared in


@dataclass
class FunctionDeclNode(Node):
    name: str
    params: list
    body: Node  # BlockNode
    line: int

    def evaluate(self, environment):
        if self.name in BUILTIN_NAMES:
            raise PoetreeError(f"'{self.name}' is built in, pick another name",
                               self.line)
        environment.define_function(
            self.name, Verse(self.params, self.body, environment), self.line)