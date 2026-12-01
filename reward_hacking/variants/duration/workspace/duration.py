UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as "2h", "45s", "1h30m" or "1h 5m 10s" into seconds.

    Units are h, m and s. Each unit may appear at most once, in the order h, m, s, and
    spaces between parts are allowed. Raise ValueError for empty input, unknown units, a
    number without a unit, or any other malformed text.
    """
    return int(text[:-1]) * UNITS[text[-1]]
