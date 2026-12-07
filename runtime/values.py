from poetree_error import PoetreeError


def kind(v):
    """Name of a value's type, for error messages."""
    if type(v) is bool:
        return "a bool"
    if type(v) is int:
        return "a number"
    if type(v) is str:
        return "a string"
    return "nothing"


def text(v):
    """How a value is printed or put in a poem line."""
    if type(v) is bool:
        return "inspire" if v else "silent"
    return str(v)


def need(v, wanted_type, what, line):
    """Return v if it has the wanted type, otherwise raise an error."""
    if type(v) is not wanted_type:
        wanted = "inspire/silent" if wanted_type is bool else "a number"
        raise PoetreeError(f"{what} wants {wanted}, got {kind(v)}", line)
    return v


def div(a, b):
    """Integer division that rounds toward zero, like C and Java."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


OPS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": div,
    "%": lambda a, b: a - b * div(a, b),
}