from stock import Stock
from operations import Operation


class Portfolio:
    def __init__(self, name: str):
        self.name = name
        self.stocks: dict[Stock, float] = {}  # current distribution
        self.allocated_stocks: dict[Stock, float] = {}  # aim allocation
        self.profit_loss: float = 0  # profit and loss through all rebalances

    # Define current aim to follow the stock method pattern
    def current_aim(self, aim_allocation: dict[Stock, float]) -> None:
        self.allocated_stocks = aim_allocation
        print(f"Rebalancing {self.name} to {self.format_allocations()}")

    # Eventhough the objective is to obtain the operations necessary to
    # achieve the aim, the operations are applied to the portfolio to be able
    # to process multiple rebalances and get the cost
    def rebalance(self) -> list[Operation]:
        operations = []

        for stock, allocation in self.allocated_stocks.items():
            current_allocation = self.stocks.get(stock, 0.0)
            diff = allocation - current_allocation
            if diff != 0:
                operations.append(Operation(stock, diff))

        return operations

    def rebalance_report(self, aim_allocation: dict[Stock, float]) -> None:
        self.current_aim(aim_allocation)
        operations = self.rebalance()

        if operations:
            print("\n".join([f"- {operation}" for operation in operations]))
        else:
            print("No rebalancing needed")

        self.apply_operations(operations)
        print(f"New allocation: {self.format_allocations()}")

        cost = self.calculate_rebalance_cost(operations)
        print(f"Balance cost: ${cost:.2f}\n")

    # To take advantage of the __str__ method of the Stock class
    def format_allocations(self) -> str:
        formatted_items = []
        for stock, percentage in self.allocated_stocks.items():
            formatted_items.append(f"{stock.name}: {percentage:.1%}")

        return "{" + ", ".join(formatted_items) + "}"

    def apply_operations(self, operations: list[Operation]) -> None:
        for operation in operations:
            current_allocation = self.stocks.get(operation.stock, 0.0)
            new_allocation = current_allocation + operation.amount

            if new_allocation > 0:
                self.stocks[operation.stock] = new_allocation
            elif operation.stock in self.stocks:
                del self.stocks[operation.stock]

    # I want to use the current stock to do someting, so what's better than
    # calculate the balance's cost?
    def get_balance_cost(self) -> float:
        cost = sum([operation.cost() for operation in self.operations])
        self.profit_loss += cost

        return cost
