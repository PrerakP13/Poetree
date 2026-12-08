"""
Base AST node class.
"""


class Node:
    """
    Base AST node.
    """

    def evaluate(self, environment):
        """
        Evaluates the node.

        Args:
            environment: Runtime environment.

        Raises:
            NotImplementedError
        """
        raise NotImplementedError()