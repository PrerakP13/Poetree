import re

# form: (number of lines, syllables per line, rhyme scheme)
FORMS = {
    "haiku": (3, [5, 7, 5], ""),
    "couplet": (2, [], "AA"),
    "limerick": (5, [], "AABBA"),
    "sonnet": (14, [], "ABABCDCDEFEFGG"),
}


def _letters(word):
    """Lowercase a word and drop everything that isn't a letter."""
    return re.sub(r"[^a-z]", "", word.lower())


def _word_syllables(word):
    """Rough syllable count: groups of vowels, minus a silent final e."""
    word = _letters(word)
    if word == "":
        return 0
    count = len(re.findall(r"[aeiouy]+", word))
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def syllables(text):
    """Syllables in a whole line."""
    return sum(_word_syllables(w) for w in text.split())


def _ending(text):
    """The rhyming part of a line: last vowel group to the end."""
    words = [_letters(w) for w in text.split()]
    words = [w for w in words if w != ""]
    if not words:
        return ""
    
    word = words[-1]
    silent = len(word) > 2 and word[-1] == "e" and word[-2] not in "aeiouy"
    stem = word[:-1] if silent else word
    match = re.search(r"[aeiouy]+[^aeiouy]*$", stem)
    if match is None:
        return word
    return match.group() + ("e" if silent else "")


def rhymes(a, b):
    """Two lines rhyme if their endings match."""
    return _ending(a) != "" and _ending(a) == _ending(b)


def problems(poem):
    """List of reasons the poem breaks its form (empty means it fits)."""
    count, counts, scheme = FORMS[poem.form]
    lines = poem.lines()
    if len(lines) != count:
        return [f"The poem has {len(lines)} lines; a {poem.form} "
                f"needs {count}."]
    found = []
    for i, wanted in enumerate(counts):
        got = syllables(lines[i])
        if got != wanted:
            found.append(f"Line {i + 1} has {got} syllables; a {poem.form} "
                         f"needs {wanted}.")
    for i, letter in enumerate(scheme):
        first = scheme.index(letter)
        if first != i and not rhymes(lines[first], lines[i]):
            found.append(f"Lines {first + 1} and {i + 1} should rhyme.")
    return found