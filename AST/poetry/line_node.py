from ..node import Node
from poetree_error import PoetreeError


class LineNode(Node):
    """Represents a line in a stanza"""

    def __init__(self, value, line):
        """Stores the expression and line number"""
        self.value = value
        self.line = line

    def evaluate(self, environment):
        """Adds a line to the current stanza"""

        poem = environment.poem

        if poem is None or getattr(poem, "current_stanza", None) is None:
            raise PoetreeError("Line must be inside a stanza", self.line)

        text = self.value.evaluate(environment)

        if text is True:
            text = "inspire"
        elif text is False:
            text = "silent"

        poem.current_stanza.append(str(text))