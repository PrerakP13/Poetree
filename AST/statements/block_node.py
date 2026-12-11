from dataclasses import dataclass

from AST.node import Node
from runtime.environment import Environment

##
# @brief Represents a sequence of statements.
#
# Executes statements in order.
#
@dataclass
class BlockNode(Node):
    statements: list  # Nodes, run in order; a block shares its scope
    line: int

    def evaluate(self, environment):
         local = Environment(parent=environment)
         for statement in self.statements:
            statement.evaluate(local)

    

    