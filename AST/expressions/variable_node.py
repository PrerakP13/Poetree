from AST.node import Node

##
# @brief Represents a variable lookup expression.
#
# Retrieves the value of a variable from the current
# environment during evaluation.
#
class VariableNode(Node):
    """
    Variable lookup.
    """

    def __init__(self, name_token):
        self.name = name_token.text
        self.token = name_token

    def evaluate(self, environment):
        return environment.lookup_variable(self.name, self.token.line)

    def __repr__(self):
        return f"VariableNode({self.name})"