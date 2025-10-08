from stock import Stock
from operations import Operation


class Portfolio:
    def __init__(self, name: str):
        self.name = name
        self.stocks: dict[Stock, float] = {}  # current distribution
        self.allocated_stocks: dict[Stock, float] = {}  # aim allocation
        self.operations: list[Operation] = []  # operations to be applied

    # Define current aim to follow the stock method pattern
    def current_aim(self, aim_allocation: dict[Stock, float]) -> None:
        self.allocated_stocks = aim_allocation
        print(f"Rebalancing {self.name} to {self.format_allocations()}")

    # Eventhough the objective is to obtain the operations necessary to
    # achieve the aim, the operations are applied to the portfolio to be able
    # to process multiple rebalances
    def rebalance(self):
        self.operations = []

        for stock, allocation in self.allocated_stocks.items():
            if stock in self.stocks:
                diff = allocation - self.stocks[stock]
                self.operations.append(Operation(stock, diff))
            else:
                self.operations.append(Operation(stock, allocation))

    # To show the results in a readable format
    def rebalance_report(self, aim_allocation: dict[Stock, float]) -> None:
        self.current_aim(aim_allocation)
        self.rebalance()

        print("\n".join([f"- {operation}" for operation in self.operations]))

        self.apply_operations()

        print(f"New allocation: {self.format_allocations()}\n")

    # To take advantage of the __str__ method of the Stock class
    def format_allocations(self) -> str:
        formatted_items = []
        for stock, percentage in self.allocated_stocks.items():
            formatted_items.append(f"{stock.name}: {percentage:.1%}")

        return "{" + ", ".join(formatted_items) + "}"

    # To apply the operations to the portfolio and confirm the rebalance
    # is correct
    def apply_operations(self) -> None:
        for operation in self.operations:
            if operation.stock not in self.stocks:
                self.stocks[operation.stock] = 0

            self.stocks[operation.stock] += operation.amount

            if self.stocks[operation.stock] == 0:
                del self.stocks[operation.stock]
