from dataclasses import dataclass

from ast.node import Node


@dataclass
class BlockNode(Node):
    statements: list  # Nodes, run in order; a block shares its scope
    line: int

    def evaluate(self, environment):
        for statement in self.statements:
            statement.evaluate(environment)