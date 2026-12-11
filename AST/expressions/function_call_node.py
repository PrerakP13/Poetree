from AST.node import Node

from runtime.environment import Environment
from runtime_exception import ReturnException
from poetree_error import PoetreeError
from runtime.builtin_verses import BUILTINS

##
# @brief Represents a verse call expression.
#
# Evaluates argument expressions, creates a new
# scope, and executes the target verse.
#
class FunctionCallNode(Node):

    def __init__(self, name_token, arguments):

        self.name = name_token.text
        self.token = name_token
        self.arguments = arguments

    def evaluate(self, environment):
        if self.name in BUILTINS:

            count, run = BUILTINS[self.name]

            values = [
                argument.evaluate(environment)
                for argument in self.arguments
            ]

            if len(values) != count:

                raise PoetreeError(
                    f"Function '{self.name}' expects "
                    f"{count} arguments "
                    f"but received {len(values)}.",
                    self.token.line
                )

            return run(values, environment.poem, self.token.line)

        # Built-in functions
        if self.name == "length":

            values = [
                argument.evaluate(environment)
                for argument in self.arguments
            ]

            if len(values) != 1:
                raise PoetreeError(
                    "length() expects 1 argument",
                    self.token.line
                )

            if not isinstance(values[0], (str, list)):
                raise PoetreeError(
                    "length() expects a string or list",
                    self.token.line
                )

            return len(values[0])

        # User-defined functions
        function = environment.lookup_function(
            self.name,
            self.token.line
        )

        values = [
            argument.evaluate(environment)
            for argument in self.arguments
        ]

        if len(values) != len(function.params):
            raise PoetreeError(
                f"Function '{self.name}' expects "
                f"{len(function.params)} arguments "
                f"but received {len(values)}.",
                self.token.line
            )

        local_scope = Environment(
            parent=function.closure
        )

        local_scope.poem = environment.poem

        for parameter, value in zip(function.params, values):
            local_scope.define(
                parameter,
                value,
                self.token.line
            )

        try:
            function.body.evaluate(local_scope)

        except ReturnException as result:
            return result.value

        return None
