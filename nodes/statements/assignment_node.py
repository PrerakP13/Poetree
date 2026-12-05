from dataclasses import dataclass

from nodes.node import Node


@dataclass
class AssignmentNode(Node):
    name: str
    value: Node
    line: int

    def evaluate(self, environment):
        environment.assign(self.name, self.value.evaluate(environment),
                           self.line)