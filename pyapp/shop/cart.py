class Cart:
    def __init__(self):
        self.items = []

    def add(self, name: str, qty: int = 1):
        self.items.append((name, qty))

    def count(self) -> int:
        return sum(q for _, q in self.items)
