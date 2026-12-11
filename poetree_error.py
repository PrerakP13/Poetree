##
# @brief Represents an interpreter error.
#
# Stores an error message and source line
# number for user-friendly error reporting.
#
class PoetreeError(Exception):

    def __init__(self, message: str, line: int) -> None:
        super().__init__(message)
        self.message = message
        self.line = line

    def __str__(self) -> str:
        return f"Error on line {self.line}: {self.message}"