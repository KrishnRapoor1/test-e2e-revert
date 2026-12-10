def price_with_tax(amount: float, rate: float = 0.08) -> float:
    return round(amount * (1 + rate), 2)
