from dataclasses import dataclass

from nodes.node import Node
from runtime.values import need


@dataclass
class IfNode(Node):
    branches: list #condition Node, blocknode pairs when otherwise when
    otherwise: Node#BlockNode or None
    line: int

    def evaluate(self, environment):
        for condition, block in self.branches:
            if need(condition.evaluate(environment), bool, "when",
                    condition.line):
                block.evaluate(environment)
                return
        if self.otherwise is not None:
            self.otherwise.evaluate(environment)