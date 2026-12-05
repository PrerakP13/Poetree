class Node:
    """Base of every AST node (the Interpreter pattern's AbstractExpression).

    Every node stores the source line it came from and evaluates itself.
    """

    line = 0

    def evaluate(self, environment):
        raise NotImplementedError