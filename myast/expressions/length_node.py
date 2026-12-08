from myast.node import Node


class LengthNode(Node):
    """
    length(expression)
    """

    def __init__(self, expression):
        self.expression = expression

    def evaluate(self, environment):

        value = self.expression.evaluate(environment)

        return len(str(value))

    def __repr__(self):
        return f"LengthNode({self.expression})"