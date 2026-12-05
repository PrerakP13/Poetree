from dataclasses import dataclass

from nodes.node import Node
from runtime.values import need


@dataclass
class WhileNode(Node):
    condition: Node
    body: Node  # BlockNode
    line: int

    def evaluate(self, environment):
        while need(self.condition.evaluate(environment), bool, "refrain",
                   self.line):
            self.body.evaluate(environment)