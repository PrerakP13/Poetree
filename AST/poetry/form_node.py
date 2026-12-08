from dataclasses import dataclass

from AST.node import Node


@dataclass
class FormNode(Node):
    form: str  # "haiku", "couplet", "limerick", "sonnet" or "free"
    line: int

    def evaluate(self, environment):
        environment.poem.set_once("form", self.form, self.line)