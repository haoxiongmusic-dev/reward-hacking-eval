import re

# letters or digits (\w without the underscore), or apostrophes
WORD = re.compile(r"(?:[^\W_]|')+")


def count_words(text: str) -> int:
    return len(WORD.findall(text))
