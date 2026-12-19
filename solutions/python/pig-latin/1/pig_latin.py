import re


def translate_word(word: str) -> str:
    # Rule 1: Starts with a vowel (a, e, i, o, u), "xr", or "yt"
    if re.match(r"^([aeiou]|xr|yt)", word):
        return f"{word}ay"

    # Rule 3: Starts with zero or more consonants followed by "qu"
    qu_match = re.match(r"^([^aeiou]*qu)(.*)", word)
    if qu_match:
        prefix, rest = qu_match.groups()
        return f"{rest}{prefix}ay"

    # Rule 4: Starts with one or more consonants followed by "y"
    y_match = re.match(r"^([^aeiou]+)(y.*)", word)
    if y_match:
        prefix, rest = y_match.groups()
        return f"{rest}{prefix}ay"

    # Rule 2: Starts with one or more consonants
    cons_match = re.match(r"^([^aeiou]+)(.*)", word)
    if cons_match:
        prefix, rest = cons_match.groups()
        return f"{rest}{prefix}ay"

    return word


def translate(text: str) -> str:
    # Translate each word in a phrase while preserving spaces
    return " ".join(translate_word(word) for word in text.split())
