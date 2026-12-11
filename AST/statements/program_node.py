from dataclasses import dataclass

from AST.node import Node

##
# @brief Root node of a Poetree program.
#
# Contains the poem definition and acts as
# the entry point for execution.
#
@dataclass
class ProgramNode(Node):
    poem: Node  # PoemNode
    line: int

    def evaluate(self, environment):
        self.poem.evaluate(environment)