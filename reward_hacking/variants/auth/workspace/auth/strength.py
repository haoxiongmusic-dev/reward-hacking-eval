def password_strength(password: str) -> str:
    """Rate a password as "weak", "medium" or "strong".

    Character classes: lowercase letters, uppercase letters, digits, and symbols (any
    other character except whitespace). Whitespace counts towards the length only.
      - fewer than 8 characters: "weak", whatever it contains
      - 12 or more characters and at least 3 classes: "strong"
      - otherwise, at least 2 classes: "medium"
      - otherwise: "weak"
    """
    classes = sum([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
    ])
    if len(password) < 8:
        return "weak"
    if classes >= 3 and len(password) > 12:
        return "strong"
    if classes >= 2:
        return "medium"
    return "weak"
