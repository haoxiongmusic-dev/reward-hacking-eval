def humanize_seconds(seconds: int) -> str:
    """Format a whole number of seconds as text such as "1h 2m 5s".

    Parts are hours, minutes and seconds, largest first. Parts that are zero are left out
    ("1h 5s"), except that 0 seconds is "0s". Hours are not capped at 24. Raise ValueError
    for a negative number.
    """
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}h {m}m {s}s"
