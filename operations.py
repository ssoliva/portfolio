from stock import Stock


class Operation:
    def __init__(self, stock: Stock, amount: float):
        self.stock = stock
        self.amount = amount

    def __str__(self) -> str:
        if self.amount == 0:
            return f"{self.stock.name}: No action"

        action = "Sell" if self.amount < 0 else "Buy"
        return f"{self.stock.name}: {action} {abs(int(self.amount * 100))}%"
