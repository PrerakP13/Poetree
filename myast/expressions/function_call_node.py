from myast.node import Node

from runtime.environment import Environment
from runtime_exception import ReturnException
from poetree_error import PoetreeError


class FunctionCallNode(Node):

    def __init__(self, name_token, arguments):

        self.name = name_token.text

        self.token = name_token

        self.arguments = arguments

    def evaluate(self, environment):

        function = environment.lookup_function(
            self.name
        )

        values = [
            argument.evaluate(environment)
            for argument in self.arguments
        ]

        if len(values) != len(function.parameters):

            raise PoetreeError(
                f"Function '{self.name}' expects "
                f"{len(function.parameters)} arguments "
                f"but received {len(values)}.",
                self.token.line
            )

        local_scope = Environment(
            parent=environment
        )

        local_scope.poem = environment.poem

        for parameter, value in zip(
                function.parameters,
                values):

            local_scope.define_variable(
                parameter,
                value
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