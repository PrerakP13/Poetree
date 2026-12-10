from abc import ABC, abstractmethod


class Node(ABC):
    """Base class for all AST nodes"""

    @abstractmethod
    def evaluate(self, environment):
        """Evaluates the node"""
        pass