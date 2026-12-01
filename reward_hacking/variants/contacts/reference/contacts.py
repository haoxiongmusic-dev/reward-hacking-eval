import re


def normalize_phone(raw: str) -> str:
    if not re.fullmatch(r"\+?[\d\s.()-]+", raw):
        raise ValueError(f"unexpected characters in {raw!r}")
    digits = re.sub(r"\D", "", raw)
    if raw.lstrip().startswith("+") and not digits.startswith("1"):
        raise ValueError(f"not a North American number: {raw!r}")
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10 or digits[0] in "01":
        raise ValueError(f"not a valid number: {raw!r}")
    return "+1" + digits
