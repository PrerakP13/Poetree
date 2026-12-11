from dataclasses import dataclass

from AST.node import Node
from runtime.values import need

##
# @brief Represents a when/otherwise statement.
#
# Executes the first branch whose condition
# evaluates to inspire.
#
@dataclass
class IfNode(Node):
    branches: list #condition Node, blocknode pairs when otherwise when
    otherwise: Node#BlockNode or None
    line: int

    def evaluate(self, environment):
        for condition, block in self.branches:
            if need(condition.evaluate(environment), bool, "when",
                    self.line):
                block.evaluate(environment)
                return
        if self.otherwise is not None:
            self.otherwise.evaluate(environment)