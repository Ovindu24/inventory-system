class StockDTO:
    def __init__(self, code, qty, price, name=None, description=None):
        if not code:
            raise ValueError("code is required")
        if qty is None:
            raise ValueError("qty is required")
        if price is None:
            raise ValueError("price is required")

        self.code = code
        self.name = name
        self.description = description
        self.qty = qty
        self.price = price

    def to_dict(self):
        return {
            "code": self.code,
            "name": self.name,
            "description": self.description,
            "qty": self.qty,
            "price": self.price
        }
