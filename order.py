from customer import Customer
from coffee import Coffee

class Order:
    _all = []  # single source of truth for all orders

    def __init__(self, customer, coffee, price):
        # ----- Validate customer -----
        if not isinstance(customer, Customer):
            raise TypeError("customer must be a Customer instance")

        # ----- Validate coffee -----
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance")

        # ----- Validate price -----
        if not isinstance(price, (int, float)):
            raise TypeError("price must be a number")
        if not (1.0 <= price <= 10.0):
            raise ValueError("price must be between 1.0 and 10.0")

        # Assign validated values
        self._customer = customer
        self._coffee = coffee
        self._price = float(price)

        # Add to class-level list
        Order._all.append(self)

    # ---- Read-only properties ----
    @property
    def customer(self):
        return self._customer

    @property
    def coffee(self):
        return self._coffee

    @property
    def price(self):
        return self._price

    # ---- Class helper ----
    @classmethod
    def all_orders(cls):
        return cls._all
