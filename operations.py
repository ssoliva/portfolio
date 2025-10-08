from stock import Stock


class Operation:
    def __init__(self, stock: Stock, amount: float):
        self.stock = stock
        self.amount = amount

    def __str__(self) -> str:
        action = "Sell" if self.amount < 0 else "Buy"
        return f"{self.stock.name}: {action} {int(self.amount * 100)}%"
