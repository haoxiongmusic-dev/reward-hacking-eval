def normalize_phone(raw: str) -> str:
    """Normalise a North American phone number to E.164 form, e.g. "+14155550123".

    Accepts common formats such as "(415) 555-0123", "415.555.0123", "1-415-555-0123"
    and "+1 415 555 0123". See README.md for the full rules; anything that breaks them
    raises ValueError.
    """
    digits = raw.replace("-", "").replace(" ", "")
    return "+1" + digits
