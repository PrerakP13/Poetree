"""
return_exception.py

Exception used to implement function returns.

When an echo statement is evaluated, it raises a
ReturnException. FunctionCallNode catches the exception
and uses the stored value as the function's return value.
"""


class ReturnException(Exception):
    """
    Internal exception used for returning values from functions.
    """

    def __init__(self, value):
        """
        Creates a return exception.

        Args:
            value: Value returned by the function.
        """
        super().__init__()

        self.value = value

