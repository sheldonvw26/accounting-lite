class Product:
    def __init__(self, id=None, description="", price=0.0):                 #set id to none for defualt
        self.id = id
        self.description = description
        self.price = price

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "price": self.price
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            data["id"],
            data["description"],
            data["price"]
        )

    def update_description(self, new_description):
        self.description = new_description

    def update_price(self, new_price):
        self.price = new_price