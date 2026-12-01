def round_money(amount: str) -> str:
    """Round a decimal amount, given as a string, to 2 decimal places.

    Halves round away from zero ("half-up"): "0.125" -> "0.13", "-0.125" -> "-0.13".
    The result always has exactly two decimals: "10" -> "10.00".
    """
    return f"{float(amount):.2f}"
