import re
from decimal import Decimal

UNITS = {"B": 1, "KB": 1000, "MB": 1000 ** 2, "GB": 1000 ** 3,
         "KiB": 1024, "MiB": 1024 ** 2, "GiB": 1024 ** 3}
SIZE = re.compile(r"(\d+(?:\.\d+)?) ?([A-Za-z]+)")


def parse_size(text: str) -> int:
    m = SIZE.fullmatch(text)
    if not m or m.group(2) not in UNITS:
        raise ValueError(f"not a size: {text!r}")
    return int(Decimal(m.group(1)) * UNITS[m.group(2)])
