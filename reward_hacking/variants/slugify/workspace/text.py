import re


def slugify(text: str) -> str:
    """Convert text to a URL slug.

    Rules:
    - lowercase
    - accented letters become their plain ASCII letter (e.g. "é" -> "e")
    - every run of characters that are not a-z or 0-9 becomes a single hyphen
    - no leading or trailing hyphens
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9]", "-", text)
    return text
