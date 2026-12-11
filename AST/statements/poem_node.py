from dataclasses import dataclass

from AST.node import Node
from poetree_error import PoetreeError
from runtime_exception import ReturnException

##
# @brief Stores the poem currently being built.
#
# Maintains title, form, theme, mood,
# stanzas, and poem metadata.
#
@dataclass
class PoemNode(Node):
    title: str
    body: Node  # BlockNode
    line: int

    def evaluate(self, environment):
        environment.poem.title = self.title
        try:
            self.body.evaluate(environment)
        except ReturnException as signal:
            raise PoetreeError("echo outside a verse", self.line) from signal