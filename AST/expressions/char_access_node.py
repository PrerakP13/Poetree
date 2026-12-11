from AST.node import Node

from poetree_error import PoetreeError

##
# @brief Represents string character access.
#
# Evaluates expressions such as text[index].
#
class CharAccessNode(Node):
    """
    expression[index]
    """

    def __init__(self, expression, index, line):
        self.line = line
        self.expression = expression
        self.index = index

    def evaluate(self, environment):

        text = str(
            self.expression.evaluate(environment)
        )

        idx = self.index.evaluate(environment)

        if idx < 0 or idx >= len(text):
            raise PoetreeError(
                f"Character index {idx} is out of range.",
                self.line
            )

        return text[idx]

    def __repr__(self):
        return (
            f"CharAccessNode("
            f"{self.expression}, "
            f"{self.index})"
        )