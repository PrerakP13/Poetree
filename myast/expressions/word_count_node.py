from myast.node import Node


class WordCountNode(Node):
    """
    wordCount()
    """

    def evaluate(self, environment):

        total = 0

        for stanza in environment.poem.stanzas:

            for line in stanza:
                total += len(line.split())

        return total

    def __repr__(self):
        return "WordCountNode()"