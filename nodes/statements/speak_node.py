from dataclasses import dataclass

from nodes.node import Node
from poetree_error import PoetreeError
from runtime.values import text


@dataclass
class SpeakNode(Node):
    value: Node
    line: int

    def evaluate(self, environment):
        v = self.value.evaluate(environment)
        if v is None:
            raise PoetreeError("nothing to speak (verse didn't echo)",
                               self.line)
        print(text(v))