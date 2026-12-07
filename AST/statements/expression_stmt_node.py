from dataclasses import dataclass

from AST.node import Node


@dataclass
class ExpressionStmtNode(Node):
    expression: Node
    line: int

    def evaluate(self, environment):
        self.expression.evaluate(environment)