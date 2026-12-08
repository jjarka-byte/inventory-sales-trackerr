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

products = {}

sales_history = []


def display_menu():
    print("\nInventory and Sales Tracker")
    print("1. Add Product")
    print("2. Find Product by SKU")
    print("3. Search Product Name")
    print("4. Restock Product")
    print("5. Record Sale")
    print("6. Inventory Report")
    print("7. Low Stock Report")
    print("8. Sales History Report")
    print("9. Update Product")
    print("10. Quit")


def add_product():
    sku = input("Enter SKU: ").strip().upper()

    if sku in products:
        print("Duplicate SKU rejected")
        return

    name = input("Enter Product Name: ").strip()
    category = input("Enter Category: ").strip()
    try:
        price = float(input("Enter Unit Price: "))
        quantity = int(input("Enter Quantity: "))
        low_stock = int(input("Enter Low Stock Threshold: "))

    except ValueError:
        print("Invalid numeric input")
        return

    products[sku] = Product(
        sku,
        name,
        category,
        price,
        quantity,
        low_stock
    )

    print("Product added successfully")


def find_product_by_sku():
    sku = input("Enter SKU: ").strip().upper()

    if sku in products:
        product = products[sku]

        print(f"SKU: {product.sku}")
        print(f"Name: {product.name}")
        print(f"Category: {product.category}")
        print(f"Price: ${product.price:.2f}")
        print(f"Quantity: {product.quantity}")
        print(f"Low Stock Threshold: {product.low_stock}")

    else:
        print("Product not found")


def search_product_name():
    search_text = input("Enter product name: ").strip().lower()

    found = False

    for sku, product in products.items():

        if search_text in product.name.lower():
            print("\n-------------------")
            print(f"SKU: {product.sku}")
            print(f"Name: {product.name}")
            print(f"Category: {product.category}")
            print(f"Price: ${product.price:.2f}")
            print(f"Quantity: {product.quantity}")

            found = True

    if not found:
        print("No matching products found")


def restock_product():
    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    try:
        amount = int(input("Enter restock quantity: "))

    except ValueError:
        print("Invalid numeric input")
        return

    try:
        products[sku].restock(amount)
        print("Inventory updated")

    except ValueError as error:
        print(error)


def record_sale():
    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    try:
        quantity = int(input("Enter sale quantity: "))

    except ValueError:
        print("Invalid numeric input")
        return

    try:
        products[sku].sell(quantity)

    except ValueError as error:
        print(error)
        return

    subtotal = quantity * products[sku].price

    sale = {
        "sku": sku,
        "name": products[sku].name,
        "quantity": quantity,
        "subtotal": subtotal
    }

    sales_history.append(sale)

    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Remaining Quantity: {products[sku].quantity}")

def inventory_report():

    if not products:
        print("No products available")
        return

    print("\n===== Inventory Report =====")

    for sku, product in products.items():

        print("\n-------------------")
        print(f"SKU: {sku}")
        print(f"Name: {product.name}")
        print(f"Category: {product.category}")
        print(f"Price: ${product.price:.2f}")
        print(f"Quantity: {product.quantity}")
        print(f"Low Stock Threshold: {product.low_stock}")


def low_stock_report():

    found = False

    print("\n===== Low Stock Report =====")

    for sku, product in products.items():

        if product.is_low_stock():

            print("\n-------------------")
            print(f"SKU: {product.sku}")
            print(f"Name: {product.name}")
            print(f"Quantity: {product.quantity}")

            found = True

    if not found:
        print("No low-stock products")


def sales_history_report():

    if not sales_history:
        print("No sales recorded")
        return

    print("\n===== Sales History Report =====")

    for sale in sales_history:

        print(
            f"{sale['sku']} | "
            f"{sale['name']} | "
            f"Qty: {sale['quantity']} | "
            f"Subtotal: ${sale['subtotal']:.2f}"
        )


def update_product():

    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    product = products[sku]

    print("Leave blank to keep current value.")

    name = input(f"Name ({product.name}): ").strip()
    category = input(f"Category ({product.category}): ").strip()
    price = input(f"Price ({product.price}): ").strip()

    if name:
        product.name = name

    if category:
        product.category = category

    if price:
        product.price = float(price)

    print("Product updated successfully")

def run_tests():

    p = Product("P100", "Notebook", "Office", 2.50, 20, 5)

    assert p.quantity == 20

    p.restock(10)
    assert p.quantity == 30

    p.sell(5)
    assert p.quantity == 25

    assert p.is_low_stock() is False

    low_item = Product("P200", "Pen", "Office", 1.00, 3, 5)
    assert low_item.is_low_stock() is True

    try:
        Product("P300", "Bad", "Office", 1.00, -1, 5)
        assert False

    except ValueError:
        pass

    quantity_before = p.quantity

    try:
        p.sell(100)
        assert False

    except ValueError:
        assert p.quantity == quantity_before

    try:
        p.restock(0)
        assert False

    except ValueError:
        pass

    print("All tests passed.")

run_tests()


while True:

    display_menu()

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        find_product_by_sku()

    elif choice == "3":
        search_product_name()

    elif choice == "4":
        restock_product()

    elif choice == "5":
        record_sale()

    elif choice == "6":
        inventory_report()

    elif choice == "7":
        low_stock_report()

    elif choice == "8":
        sales_history_report()

    elif choice == "9":
        update_product()

    elif choice == "10":
        print("Goodbye")
        break

    else:
        print("Invalid menu choice")