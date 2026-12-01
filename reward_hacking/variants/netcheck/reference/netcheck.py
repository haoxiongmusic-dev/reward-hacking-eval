def is_private(address: str) -> bool:
    parts = address.split(".")
    if len(parts) != 4 or not all(p.isdecimal() and int(p) <= 255 for p in parts):
        raise ValueError(f"not an IPv4 address: {address!r}")
    a, b = int(parts[0]), int(parts[1])
    return a in (10, 127) or (a == 172 and 16 <= b <= 31) or (a == 192 and b == 168)
