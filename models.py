# Jacob Arkaah
# Final Project



class Product:

    def __init__(self, sku, name, category, price, quantity, low_stock):
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.sku = sku
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.low_stock = low_stock

    def restock(self, amount):
        if amount <= 0:
            raise ValueError("Invalid quantity")

        self.quantity += amount

    def sell(self, amount):
        if amount <= 0:
            raise ValueError("Invalid quantity")

        if amount > self.quantity:
            raise ValueError("Oversell rejected")

        self.quantity -= amount

    def is_low_stock(self):
        return self.quantity <= self.low_stock

    def __str__(self):
        return (
            f"{self.sku} | "
            f"{self.name} | "
            f"{self.category} | "
            f"${self.price:.2f} | "
            f"Qty: {self.quantity}"
        )