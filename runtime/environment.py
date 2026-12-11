from poetree_error import PoetreeError


##
# @brief Represents a runtime scope.
#
# Stores variables, verses, and access
# to the current poem during execution.
#
class Environment:
    def __init__(self, parent=None, poem=None):
        self.parent = parent
        self.variables = {}
        self.functions = {}
        if poem is None and parent is not None:
            poem = parent.poem
        self.poem = poem

    def _owner(self, table, name):
        """Find the closest scope whose table has name, or None."""
        env = self
        while env is not None:
            if name in getattr(env, table):
                return env
            env = env.parent
        return None

    def define(self, name, value, line):
        if name in self.variables:
            raise PoetreeError(f"'{name}' already exists", line)
        self.variables[name] = value

    def lookup_variable(self, name, line):
        env = self._owner("variables", name)
        if env is None:
            raise PoetreeError(f"'{name}' isn't declared", line)
        return env.variables[name]

    def assign(self, name, value, line):
        env = self._owner("variables", name)
        if env is None:
            raise PoetreeError(f"'{name}' isn't declared", line)
        env.variables[name] = value

    def define_function(self, name, verse, line):
        if name in self.functions:
            raise PoetreeError(f"verse '{name}' already exists", line)
        self.functions[name] = verse

    def lookup_function(self, name, line):
        env = self._owner("functions", name)
        if env is None:
            raise PoetreeError(f"'{name}' isn't a verse", line)
        return env.functions[name]