import operator

from poetree_error import PoetreeError


def kind(v):
    names = {bool: "a bool", int: "a number", str: "a string"}
    return names.get(type(v), "nothing")


def text(v):
    if type(v) is bool:
        return "inspire" if v else "silent"
    return str(v)


def need(v, wanted_type, what, line):
    #type(v) is int, not isinstance
    #True is also an int
    if type(v) is not wanted_type:
        wanted = "inspire/silent" if wanted_type is bool else "a number"
        raise PoetreeError(f"{what} wants {wanted}, got {kind(v)}", line)
    return v


def div(a, b):
    q = abs(a) // abs(b)#rounds toward zero
    return q if (a >= 0) == (b >= 0) else -q


OPS = {
    "+": operator.add, "-": operator.sub, "*": operator.mul, "/": div,
    "%": lambda a, b: a - b * div(a, b),  # sign of the left side
    "<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge,
}