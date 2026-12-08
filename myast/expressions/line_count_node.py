from myast.node import Node


class LineCountNode(Node):
    """
    lineCount()
    """

    def evaluate(self, environment):

        total = 0

        for stanza in environment.poem.stanzas:
            total += len(stanza)

        return total

    def __repr__(self):
        return "LineCountNode()"