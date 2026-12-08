from dataclasses import dataclass

from AST.node import Node


@dataclass
class ProgramNode(Node):
    poem: Node  # PoemNode
    line: int

    def evaluate(self, environment):
        self.poem.evaluate(environment)