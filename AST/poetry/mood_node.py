from ..node import Node


class MoodNode(Node):
    """Represents the mood of a poem"""

    def __init__(self, mood, line):
        """Stores the mood and line number"""
        self.mood = mood
        self.line = line

    def evaluate(self, environment):
        """Sets the mood of the poem"""
        environment.poem.mood = self.mood