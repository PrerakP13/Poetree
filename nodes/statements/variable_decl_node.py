from dataclasses import dataclass

from nodes.node import Node


@dataclass
class VariableDeclNode(Node):
    name: str
    value: Node
    line: int

    def evaluate(self, environment):
        environment.define(self.name, self.value.evaluate(environment),
                           self.line)