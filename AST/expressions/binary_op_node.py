from AST.node import Node

from poetree_error import PoetreeError
from lexer.token import TokenType as T

##
# @brief Represents a binary expression.
#
# Supports arithmetic, comparison, equality,
# and logical operators.
#
class BinaryOpNode(Node):

    def __init__(self, left, operator, right):

        self.left = left
        self.operator = operator
        self.right = right

    def evaluate(self, environment):

        left = self.left.evaluate(environment)
        right = self.right.evaluate(environment)

        op = self.operator.type

        if op == T.PLUS:

            if isinstance(left, str) or isinstance(right, str):
                return str(left) + str(right)

            return left + right

        if op == T.MINUS:
            return left - right

        if op == T.STAR:
            return left * right

        if op == T.SLASH:

            if right == 0:
                raise PoetreeError(
                    "Division by zero.",
                    self.operator.line
                )

            return left // right

        if op == T.PERCENT:

            if right == 0:
                raise PoetreeError(
                    "Modulus by zero.",
                    self.operator.line
                )

            return left % right

        if op == T.EQUAL_EQUAL:
            return left == right

        if op == T.BANG_EQUAL:
            return left != right

        if op == T.LESS:
            return left < right

        if op == T.LESS_EQUAL:
            return left <= right

        if op == T.GREATER:
            return left > right

        if op == T.GREATER_EQUAL:
            return left >= right

        if op == T.AND:
            return bool(left) and bool(right)

        if op == T.OR:
            return bool(left) or bool(right)

        raise PoetreeError(
            f"Unsupported operator '{self.operator.text}'.",
            self.operator.line
        )

    def __repr__(self):
        return (
            f"BinaryOpNode("
            f"{self.left}, "
            f"{self.operator.text}, "
            f"{self.right})"
        )