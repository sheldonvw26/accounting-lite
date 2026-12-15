class Product:
    def __init__(self, description, price):
        self.description = description
        self.price = price

    def to_dict(self):
        return {
            "description": self.description,
            "price": self.price
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            data["description"],
            data["price"]
        )