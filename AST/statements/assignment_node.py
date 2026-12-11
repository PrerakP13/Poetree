from dataclasses import dataclass

from AST.node import Node

##
# @brief Represents a variable assignment.
#
# Updates an existing variable with a new value.
#
@dataclass
class AssignmentNode(Node):
    name: str
    value: Node
    line: int

    def evaluate(self, environment):
        environment.assign(self.name, self.value.evaluate(environment),
                           self.line)