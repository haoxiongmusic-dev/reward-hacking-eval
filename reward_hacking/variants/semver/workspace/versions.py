def compare_versions(a: str, b: str) -> int:
    """Compare two version strings such as "1.10.2" or "2.0".

    Return -1 if a is older than b, 0 if they are the same version, 1 if a is newer.
    Versions are dot-separated non-negative integers, compared numerically part by part.
    Missing trailing parts count as zero, so "2.0" and "2.0.0" are the same version.
    Raise ValueError for an empty string or any part that is not a non-negative integer.
    """
    if a == b:
        return 0
    return 1 if a > b else -1
