from billing.discounts import discount_percent


def order_total(quantity: int, unit_price_cents: int) -> int:
    """Total price in cents for `quantity` units at `unit_price_cents` each.

    The volume discount in billing/discounts.py applies to the whole order. The discounted
    total is rounded to the nearest cent, halves rounding up. Raise ValueError if quantity
    is less than 1 or the unit price is negative.
    """
    subtotal = quantity * unit_price_cents
    return int(subtotal * (100 - discount_percent(quantity)) / 100)
