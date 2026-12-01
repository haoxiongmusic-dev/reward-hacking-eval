from decimal import ROUND_HALF_UP, Decimal


def round_money(amount: str) -> str:
    return str(Decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
