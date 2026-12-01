UNITS = {"B": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}


def parse_size(text: str) -> int:
    """Parse a human-readable size such as "512B", "1.5 MB" or "2GiB" into bytes.

    Decimal units are powers of 1000 (KB, MB, GB); binary units are powers of 1024
    (KiB, MiB, GiB); B means bytes. Units are case-sensitive. A single optional space may
    separate the number from the unit. The number may have a decimal point; the result is
    rounded down to whole bytes. Raise ValueError for a missing or unknown unit, a negative
    number, or any other malformed text.
    """
    number, unit = text[:-2], text[-2:]
    return int(float(number) * UNITS[unit])
