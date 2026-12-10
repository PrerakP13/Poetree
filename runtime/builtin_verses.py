
from poetree_error import PoetreeError
from runtime import poetry
from runtime.values import need


def _length(args, poem, line):
    return len(need(args[0], str, "length", line))


def _syllables(args, poem, line):
    return poetry.syllables(need(args[0], str, "syllables", line))


def _rhymes(args, poem, line):
    first = need(args[0], str, "rhymes", line)
    second = need(args[1], str, "rhymes", line)
    return poetry.rhymes(first, second)


def _line_count(args, poem, line):
    return len(poem.lines())


def _word_count(args, poem, line):
    return sum(len(text.split()) for text in poem.lines())


def _line_at(args, poem, line):
    number = need(args[0], int, "lineAt", line)
    lines = poem.lines()
    if not 1 <= number <= len(lines):
        raise PoetreeError(
            f"no line {number} (the poem has {len(lines)})", line)
    return lines[number - 1]


def _fits(args, poem, line):
    if poem.form in (None, "free"):
        return True
    return not poetry.problems(poem)


# name -> (number of arguments, Python function)
BUILTINS = {
    "length": (1, _length),
    "syllables": (1, _syllables),
    "rhymes": (2, _rhymes),
    "lineCount": (0, _line_count),
    "wordCount": (0, _word_count),
    "lineAt": (1, _line_at),
    "fits": (0, _fits),
}