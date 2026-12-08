from myast.node import Node


class StringNode(Node):
    """
    String literal.
    """

    def __init__(self, value):
        self.value = value

    def evaluate(self, environment):
        return self.value

    def __repr__(self):
        return f"StringNode('{self.value}')"
