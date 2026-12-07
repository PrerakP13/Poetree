from ..node import Node
from poetree_error import PoetreeError


class StanzaNode(Node):
    """Represents a stanza in a poem"""

    def __init__(self, body, line):
        """Stores the body and line number"""
        self.body = body
        self.line = line

    def evaluate(self, environment):
        """Creates a stanza and evaluates its body"""

        poem = environment.poem

        if poem is None:
            raise PoetreeError("No active poem", self.line)

        if getattr(poem, "current_stanza", None) is not None:
            raise PoetreeError("Cannot create a stanza inside another stanza", self.line)

        poem.current_stanza = []
        poem.stanzas.append(poem.current_stanza)

        try:
            self.body.evaluate(environment)
        finally:
            poem.current_stanza = None