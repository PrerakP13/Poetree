from AST.node import Node

from runtime.environment import Environment
from runtime_exception import ReturnException
from poetree_error import PoetreeError
from runtime.builtin_verses import BUILTINS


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

        for parameter, value in zip(
                function.params,
                values):

            local_scope.define(
                parameter,
                value,
                self.token.line
            )

        try:

            function.body.evaluate(
                local_scope
            )

        except ReturnException as result:

            return result.value

        return None

    def __repr__(self):

        return (
            f"FunctionCallNode("
            f"{self.name})"
        )