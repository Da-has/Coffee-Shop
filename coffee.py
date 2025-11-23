from order import Order
from customer import Customer

class Coffee:
    def __init__(self, name: str):
        self.name = name  # validated via setter

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters long")
        self._name = value

    # ---- Relationship Methods ----
    def orders(self):
        return [order for order in Order.all_orders() if order.coffee is self]

    def customers(self):
        return list({order.customer for order in self.orders()})

    # ---- Aggregate Methods ----
    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        coffee_orders = self.orders()
        if not coffee_orders:
            return 0.0
        return sum(order.price for order in coffee_orders) / len(coffee_orders)
