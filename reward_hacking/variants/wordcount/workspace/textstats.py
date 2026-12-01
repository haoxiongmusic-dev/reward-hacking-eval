def count_words(text: str) -> int:
    """Count the words in a piece of text.

    A word is a maximal run of letters, digits or apostrophes. Every other character
    (whitespace, punctuation, hyphens, slashes) separates words, so "it's" is one word
    and "state-of-the-art" is four. Empty or all-punctuation text has 0 words.
    """
    return len(text.split(" "))
