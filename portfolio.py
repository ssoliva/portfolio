from stock import Stock
from operations import Operation


class Portfolio:
    def __init__(self, name: str):
        self.name = name
        self.stocks: dict[Stock, float] = {}  # current distribution
        self.allocated_stocks: dict[Stock, float] = {}  # aim allocation

    # Define current aim to follow the stock method pattern
    def current_aim(self, aim_allocation: dict[Stock, float]) -> None:
        self.allocated_stocks = aim_allocation

    def rebalance(self) -> list[Operation]:
        operations: list[Operation] = []

        # The objective is purely to get the difference between the current
        # and the aim
        for stock, allocation in self.allocated_stocks.items():
            if stock in self.stocks:
                diff = allocation - self.stocks[stock]
                operations.append(Operation(stock, diff))
            else:
                operations.append(Operation(stock, allocation))

        return operations

    # To show the results in a readable format
    def rebalance_report(self, aim_allocation: dict[Stock, float]) -> None:
        self.current_aim(aim_allocation)
        print(f"Rebalancing {self.name} to {self.format_allocations()}")

        operations = self.rebalance()

        print("\n".join([f"- {operation}" for operation in operations]))

    # To take advantage of the __str__ method of the Stock class
    def format_allocations(self) -> str:
        formatted_items = []
        for stock, percentage in self.allocated_stocks.items():
            formatted_items.append(f"{stock.name}: {percentage:.1%}")

        return "{" + ", ".join(formatted_items) + "}"
