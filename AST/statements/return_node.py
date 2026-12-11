from dataclasses import dataclass

from AST.node import Node
from runtime_exception import ReturnException

##
# @brief Represents an echo statement.
#
# Terminates verse execution and returns
# a value to the caller.
#
@dataclass
class ReturnNode(Node):
    value: Node
    line: int

    def evaluate(self, environment):
        raise ReturnException(self.value.evaluate(environment))