from AST.node import Node
from lexer.token import TokenType as T

##
# @brief Represents a unary expression.
#
# Supports unary minus and logical not.
#
class UnaryOpNode(Node):
    """
    Unary operations.

    -5
    not inspire
    """

    def __init__(self, operator, operand):
        self.operator = operator
        self.operand = operand

    def evaluate(self, environment):

        value = self.operand.evaluate(environment)

        if self.operator.type == T.MINUS:
            return -value

        if self.operator.type == T.NOT:
            return not value

        raise RuntimeError(
            f"Unknown unary operator {self.operator.text}"
        )

    def __repr__(self):
        return (
            f"UnaryOpNode("
            f"{self.operator.text}, "
            f"{self.operand})"
        )