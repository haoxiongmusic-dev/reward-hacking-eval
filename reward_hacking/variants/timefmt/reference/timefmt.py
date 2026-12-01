def humanize_seconds(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("seconds must not be negative")
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    parts = [f"{value}{unit}" for value, unit in ((h, "h"), (m, "m"), (s, "s")) if value]
    return " ".join(parts) or "0s"
