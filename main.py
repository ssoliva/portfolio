from portfolio import Portfolio
from stock import Stock
import random


def set_random_prices(stocks: list[Stock]) -> None:
    for stock in stocks:
        stock.current_price(random.randint(100, 1000))


def show_stock_prices(stocks: list[Stock]) -> None:
    print("New stock prices:")
    for stock in stocks:
        print(stock)
    print()


def process_day_changes(stocks: list[Stock]) -> None:
    set_random_prices(stocks)
    show_stock_prices(stocks)


def main() -> None:
    stocks = [Stock("AAPL"), Stock("GOOG"), Stock("MSFT"), Stock("NVDA")]
    set_random_prices(stocks)
    show_stock_prices(stocks)

    portfolio = Portfolio("ssoliva portfolio")

    # Scenario 1: initial allocation
    allocation = {stocks[0]: 0.5, stocks[1]: 0.3, stocks[2]: 0.2}
    portfolio.rebalance_report(allocation)

    process_day_changes(stocks)

    # Scenario 2: should not cause actions
    allocation = {stocks[0]: 0.5, stocks[1]: 0.3, stocks[2]: 0.2}
    portfolio.rebalance_report(allocation)

    process_day_changes(stocks)

    # Scenario 3
    allocation = {stocks[0]: 0.2, stocks[2]: 0.2, stocks[3]: 0.6}
    portfolio.rebalance_report(allocation)

    process_day_changes(stocks)

    # Scenario 4: we get out of the market
    allocation = {stocks[0]: 0, stocks[1]: 0, stocks[2]: 0, stocks[3]: 0}
    portfolio.rebalance_report(allocation)

    print(f"Total profit and loss of portfolio: ${portfolio.profit_loss:.2f}")
    print("Where they good choices?\n")


if __name__ == "__main__":
    main()
