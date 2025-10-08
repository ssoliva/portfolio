from portfolio import Portfolio
from stock import Stock
import random


def set_random_prices(stocks: list[Stock]) -> None:
    for stock in stocks:
        stock.current_price(random.randint(100, 1000))


def main() -> None:
    stocks = [Stock("AAPL"), Stock("GOOG"), Stock("MSFT"), Stock("NVDA")]
    set_random_prices(stocks)

    portfolio = Portfolio("ssoliva portfolio")

    # Scenario 1: initial allocation
    allocation = {stocks[0]: 0.5, stocks[1]: 0.3, stocks[2]: 0.2}
    portfolio.rebalance_report(allocation)

    # Scenario 2: should not cause actions
    allocation = {stocks[0]: 0.5, stocks[1]: 0.3, stocks[2]: 0.2}
    portfolio.rebalance_report(allocation)

    # Scenario 3
    allocation = {stocks[0]: 0.2, stocks[2]: 0.2, stocks[3]: 0.6}
    portfolio.rebalance_report(allocation)


if __name__ == "__main__":
    main()
