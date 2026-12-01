from billing.discounts import discount_percent


def order_total(quantity: int, unit_price_cents: int) -> int:
    if quantity < 1 or unit_price_cents < 0:
        raise ValueError("quantity must be at least 1 and the price non-negative")
    hundredths = quantity * unit_price_cents * (100 - discount_percent(quantity))
    return (hundredths + 50) // 100
