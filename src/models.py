# Jacob Arkaah
# Final Project



class Product:

    def __init__(self, sku, name, category, price, quantity, low_stock):
        if not sku or not str(sku).strip():
            raise ValueError("SKU cannot be blank")
        if not name or not str(name).strip():
            raise ValueError("Name cannot be blank")
        if not category or not str(category).strip():
            raise ValueError("Category cannot be blank")
        if price <= 0:
            raise ValueError("Price must be positive")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        if low_stock < 0:
            raise ValueError("Low stock threshold cannot be negative")

        self.sku = str(sku).strip().upper()
        self.name = str(name).strip()
        self.category = str(category).strip()
        self.price = float(price)
        self.quantity = int(quantity)
        self.low_stock = int(low_stock)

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

    def to_dict(self):
        return {
            "sku": self.sku,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
            "low_stock": self.low_stock
        }

    def __str__(self):
        return (
            f"{self.sku} | "
            f"{self.name} | "
            f"{self.category} | "
            f"${self.price:.2f} | "
            f"Qty: {self.quantity}"
        )