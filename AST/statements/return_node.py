from dataclasses import dataclass

from AST.node import Node
from runtime_exception import ReturnException


@dataclass
class ReturnNode(Node):
    value: Node
    line: int

    def evaluate(self, environment):
        raise ReturnException(self.value.evaluate(environment))