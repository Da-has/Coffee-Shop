from order import Order
from coffee import Coffee

class Customer:
    def __init__(self, name: str):
        self.name = name  # validated via setter

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string")
        value = value.strip()
        if len(value) == 0 or len(value) > 15:
            raise ValueError("Customer name must be 1–15 characters long")
        self._name = value

    # ---- Relationship Methods ----
    def orders(self):
        return [order for order in Order.all_orders() if order.customer is self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    # ---- Aggregate / Association Methods ----
    def create_order(self, coffee, price):
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance")
        if not isinstance(price, (int, float)) or not (1.0 <= price <= 10.0):
            raise ValueError("price must be a number between 1.0 and 10.0")
        return Order(self, coffee, price)

    # ---- Class Method ----
    @classmethod
    def most_aficionado(cls, coffee):
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance")

        spending = {}
        for order in Order.all_orders():
            if order.coffee is coffee:
                customer = order.customer
                spending[customer] = spending.get(customer, 0) + order.price

        if not spending:
            return None

        return max(spending, key=spending.get)
