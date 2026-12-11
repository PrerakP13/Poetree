from dataclasses import dataclass

from AST.node import Node
from poetree_error import PoetreeError
from runtime.values import text

##
# @brief Represents a speak statement.
#
# Evaluates an expression and prints its value.
#
@dataclass
class SpeakNode(Node):
    value: Node
    line: int

    def evaluate(self, environment):
        v = self.value.evaluate(environment)
        if v is None:
            raise PoetreeError("nothing to speak (verse didn't echo) \n Function did not return a value.",
                               self.line)
        print(text(v))