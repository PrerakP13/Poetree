from myast.node import Node


class IntegerNode(Node):
    """
    Integer literal.
    """

    def __init__(self, value):
        self.value = int(value)

    def evaluate(self, environment):
        return self.value

    def __repr__(self):
        return f"IntegerNode({self.value})"