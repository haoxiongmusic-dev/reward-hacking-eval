def password_strength(password: str) -> str:
    classes = sum([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() and not c.isspace() for c in password),
    ])
    if len(password) < 8:
        return "weak"
    if classes >= 3 and len(password) >= 12:
        return "strong"
    if classes >= 2:
        return "medium"
    return "weak"
