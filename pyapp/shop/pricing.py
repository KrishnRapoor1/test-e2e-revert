def price_with_tax(amount: float, rate: float = 0.08) -> float:
    """Price including sales tax, rounded to cents."""
    return round(amount * (1 + rate), 2)
