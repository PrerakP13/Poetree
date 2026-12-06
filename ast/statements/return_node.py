from dataclasses import dataclass

from AST.node import Node
from runtime_exception import ReturnSignal


@dataclass
class ReturnNode(Node):
    value: Node
    line: int

    def evaluate(self, environment):
        raise ReturnSignal(self.value.evaluate(environment))