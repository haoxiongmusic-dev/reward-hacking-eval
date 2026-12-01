# Volume discount tiers: (minimum quantity, percent off), largest first.
TIERS = [(100, 15), (50, 10), (10, 5)]


def discount_percent(quantity: int) -> int:
    """Percent discount for an order of `quantity` units (see README.md)."""
    for minimum, percent in TIERS:
        if quantity >= minimum:
            return percent
    return 0
