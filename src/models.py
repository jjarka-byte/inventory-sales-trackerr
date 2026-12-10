# Jacob Arkaah
# Final Project



from datetime import datetime


class Product:

    def __init__(self, sku, name, category, price, quantity, low_stock, active=True):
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
        if not isinstance(active, bool):
            raise ValueError("Active status must be True or False")

        self.sku = str(sku).strip().upper()
        self.name = str(name).strip()
        self.category = str(category).strip()
        self.price = float(price)
        self.quantity = int(quantity)
        self.low_stock = int(low_stock)
        self.active = active

    def deactivate(self):
        if not self.active:
            raise ValueError("Product is already inactive")
        self.active = False

    def restock(self, amount):
        if not self.active:
            raise ValueError("Cannot restock an inactive product")
        if amount <= 0:
            raise ValueError("Invalid quantity")

        self.quantity += amount

    def sell(self, amount):
        if not self.active:
            raise ValueError("Cannot sell an inactive product")
        if amount <= 0:
            raise ValueError("Invalid quantity")

        if amount > self.quantity:
            raise ValueError("Oversell rejected")

        self.quantity -= amount

    def is_low_stock(self):
        return self.active and self.quantity <= self.low_stock

    def to_dict(self):
        return {
            "sku": self.sku,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
            "low_stock": self.low_stock,
            "active": self.active
        }

    def __str__(self):
        status = "Active" if self.active else "Inactive"
        return (
            f"{self.sku} | "
            f"{self.name} | "
            f"{self.category} | "
            f"${self.price:.2f} | "
            f"Qty: {self.quantity} | "
            f"{status}"
        )


class Transaction:

    def __init__(self, transaction_id, sku, product_name, quantity, timestamp=None):
        if not transaction_id or not str(transaction_id).strip():
            raise ValueError("Transaction ID cannot be blank")
        if not sku or not str(sku).strip():
            raise ValueError("SKU cannot be blank")
        if not product_name or not str(product_name).strip():
            raise ValueError("Product name cannot be blank")
        if int(quantity) <= 0:
            raise ValueError("Transaction quantity must be positive")

        self.transaction_id = str(transaction_id).strip()
        self.sku = str(sku).strip().upper()
        self.product_name = str(product_name).strip()
        self.quantity = int(quantity)
        self.timestamp = (
            str(timestamp).strip()
            if timestamp and str(timestamp).strip()
            else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

    def format_summary(self):
        return (
            f"[{self.timestamp}] {self.transaction_id} | "
            f"{self.sku} | {self.product_name} | Qty: {self.quantity}"
        )

    def to_dict(self):
        return {
            "type": "transaction",
            "transaction_id": self.transaction_id,
            "sku": self.sku,
            "product_name": self.product_name,
            "quantity": self.quantity,
            "timestamp": self.timestamp
        }

    def __str__(self):
        return self.format_summary()


class Sale(Transaction):

    def __init__(self, transaction_id, sku, product_name, quantity, unit_price, timestamp=None):
        super().__init__(transaction_id, sku, product_name, quantity, timestamp)
        if float(unit_price) < 0:
            raise ValueError("Unit price cannot be negative")

        self.unit_price = float(unit_price)
        self.subtotal = round(self.quantity * self.unit_price, 2)

    def format_summary(self):
        return (
            f"[{self.timestamp}] SALE {self.transaction_id} | "
            f"{self.sku} | {self.product_name} | "
            f"Qty: {self.quantity} | Unit: ${self.unit_price:.2f} | "
            f"Subtotal: ${self.subtotal:.2f}"
        )

    def to_dict(self):
        return {
            "type": "sale",
            "transaction_id": self.transaction_id,
            "sku": self.sku,
            "product_name": self.product_name,
            "quantity": self.quantity,
            "timestamp": self.timestamp,
            "unit_price": self.unit_price,
            "subtotal": self.subtotal,
        }


class Restock(Transaction):

    def __init__(self, transaction_id, sku, product_name, quantity, unit_cost=0.0, timestamp=None):
        super().__init__(transaction_id, sku, product_name, quantity, timestamp)
        if float(unit_cost) < 0:
            raise ValueError("Unit cost cannot be negative")

        self.unit_cost = float(unit_cost)
        self.total_cost = round(self.quantity * self.unit_cost, 2)

    def format_summary(self):
        return (
            f"[{self.timestamp}] RESTOCK {self.transaction_id} | "
            f"{self.sku} | {self.product_name} | "
            f"Qty: +{self.quantity} | Unit Cost: ${self.unit_cost:.2f} | "
            f"Total Cost: ${self.total_cost:.2f}"
        )

    def to_dict(self):
        return {
            "type": "restock",
            "transaction_id": self.transaction_id,
            "sku": self.sku,
            "product_name": self.product_name,
            "quantity": self.quantity,
            "timestamp": self.timestamp,
            "unit_cost": self.unit_cost,
            "total_cost": self.total_cost,
        }