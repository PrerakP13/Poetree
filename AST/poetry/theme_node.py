from AST.node import Node


class ThemeNode(Node):
    """Represents the theme of a poem"""

    def __init__(self, theme, line):
        """Stores the theme and line number"""
        self.theme = theme
        self.line = line

    def evaluate(self, environment):
        """Sets the theme of the current poem"""
        environment.poem.theme = self.theme