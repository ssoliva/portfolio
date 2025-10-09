class Stock:
    def __init__(self, name: str):
        self.name = name
        self.prices: list[float] = []

    def current_price(self, new_price: float) -> None:
        self.prices.append(new_price)

    # Se definen los precios como una stack para poder agregar
    # y consultar nuevos precios fácilmente.
    def get_current_price(self) -> float:
        return self.prices[-1]

    def __str__(self) -> str:
        return f"{self.name}: ${self.get_current_price()}"
