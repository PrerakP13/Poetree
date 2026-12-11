from AST.node import Node
##
# @brief Represents an integer literal in the AST.
#
# Integer nodes evaluate to their stored numeric value.
#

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