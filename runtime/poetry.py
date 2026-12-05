import re
# form: (line count, syllables per line, rhyme scheme)
FORMS = {
    "haiku": (3, [5, 7, 5], ""),
    "couplet": (2, [], "AA"),
    "limerick": (5, [], "AABBA"),
    "sonnet": (14, [], "ABABCDCDEFEFGG"),
}
def _letters(word):
    return re.sub(r"[^a-z]", "", word.lower())
def _word_syllables(word):
    word = _letters(word)
    count = len(re.findall(r"[aeiouy]+", word))  # groups of vowels
    if word.endswith("e") and count > 1:  # silent final e
        count -= 1
    return max(1, count) if word else 0
def syllables(text):
    return sum(_word_syllables(w) for w in text.split())
def _ending(text):
    """The last word from its last vowel group on: "night" -> "ight"."""
    words = text.split()
    word = _letters(words[-1]) if words else ""
    match = re.search(r"[aeiouy]+[^aeiouy]*$", word)
    return match.group() if match else word
def rhymes(a, b):
    return _ending(a) != "" and _ending(a) == _ending(b)
def problems(poem):
    """Every way the poem breaks its form; an empty list means it fits."""
    if poem.form in (None, "free"):
        return []
    count, syllable_counts, scheme = FORMS[poem.form]
    lines = poem.lines()
    form = poem.form
    found = []
    if len(lines) != count:
        found.append(f"The poem has {len(lines)} lines; "
                     f"a {form} needs {count}.")
    for i, (text, needed) in enumerate(zip(lines, syllable_counts), 1):
        if syllables(text) != needed:
            found.append(f"Line {i} has {syllables(text)} syllables; "
                         f"a {form} needs {needed}.")
    if len(lines) == count:
        for i, letter in enumerate(scheme):
            first = scheme.index(letter)  # first line with the same letter
            if first < i and not rhymes(lines[first], lines[i]):
                found.append(f"Lines {first + 1} and {i + 1} should rhyme.")
    return found