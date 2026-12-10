"""
token.py

Defines the Token class used by the Poetree lexer and parser.
"""

from dataclasses import dataclass
from lexer.tokens_placeholder import TokenType


@dataclass(frozen=True)
class Token:
    """
    Represents a lexical token.

    Attributes:
        type: The category of the token.
        text: The original text from the source code.
        line: The line number where the token appears.
    """

    type: TokenType
    text: str
    line: int

    def __str__(self) -> str:
        return f"{self.type.name}('{self.text}')"

    def __repr__(self) -> str:
        return (
            f"Token("
            f"type={self.type.name}, "
            f"text='{self.text}', "
            f"line={self.line})"
        )