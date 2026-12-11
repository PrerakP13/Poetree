from dataclasses import dataclass

from AST.node import Node
from runtime.values import need

##
# @brief Represents a refrain while loop.
#
# Repeatedly executes a block while the
# condition evaluates to inspire.
#
@dataclass
class WhileNode(Node):
    condition: Node
    body: Node  # BlockNode
    line: int

    def evaluate(self, environment):
        while need(self.condition.evaluate(environment), bool, "refrain",
                   self.line):
            self.body.evaluate(environment)