from AST.node import Node

##
# @brief Represents a Poetree boolean literal.
#
# inspire evaluates to True and silent evaluates to False.
#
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