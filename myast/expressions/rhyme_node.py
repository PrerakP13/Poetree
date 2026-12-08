from myast.node import Node


class RhymeNode(Node):
    """
    rhymes(a, b)
    """

    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, environment):

        first = str(
            self.left.evaluate(environment)
        ).lower()

        second = str(
            self.right.evaluate(environment)
        ).lower()

        if len(first) < 2 or len(second) < 2:
            return False

        return first[-2:] == second[-2:]

    def __repr__(self):
        return (
            f"RhymeNode("
            f"{self.left}, "
            f"{self.right})"
        )