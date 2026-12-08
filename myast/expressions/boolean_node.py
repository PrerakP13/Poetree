from myast.node import Node


class BooleanNode(Node):
    """
    Poetree booleans.

    inspire = True
    silent = False
    """

    def __init__(self, value):
        self.value = bool(value)

    def evaluate(self, environment):
        return self.value

    def __repr__(self):
        return f"BooleanNode({self.value})"