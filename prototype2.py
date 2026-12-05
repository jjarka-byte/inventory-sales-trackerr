# Jacob Arkaah

# Final Project

products = {}


def display_menu():
    print("\nInventory and Sales Tracker")
    print("1. Add Product")
    print("2. Find Product by SKU")
    print("3. Search Product Name")
    print("4. Restock Product")
    print("5. Record Sale")
    print("6. Inventory Report")
    print("7. Quit")


def add_product():
    sku = input("Enter SKU: ").strip().upper()

    if sku in products:
        print("Duplicate SKU rejected")
        return

    name = input("Enter Product Name: ").strip()
    category = input("Enter Category: ").strip()
    price = float(input("Enter Unit Price: "))
    quantity = int(input("Enter Quantity: "))

    products[sku] = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    }

    print("Product added successfully")


def find_product_by_sku():
    sku = input("Enter SKU: ").strip().upper()

    if sku in products:
        product = products[sku]

        print(f"SKU: {sku}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Price: ${product['price']:.2f}")
        print(f"Quantity: {product['quantity']}")

    else:
        print("Product not found")


def search_product_name():
    search_text = input("Enter product name: ").strip().lower()

    found = False

    for sku, product in products.items():

        if search_text in product["name"].lower():

            print(f"\nSKU: {sku}")
            print(f"Name: {product['name']}")
            print(f"Category: {product['category']}")
            print(f"Price: ${product['price']:.2f}")
            print(f"Quantity: {product['quantity']}")

            found = True

    if not found:
        print("No matching products found")


def restock_product():
    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    amount = int(input("Enter restock quantity: "))

    if amount <= 0:
        print("Invalid quantity")
        return

    products[sku]["quantity"] += amount

    print("Inventory updated")


def record_sale():
    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    quantity = int(input("Enter sale quantity: "))

    if quantity <= 0:
        print("Invalid quantity")
        return

    if quantity > products[sku]["quantity"]:
        print("Oversell rejected")
        return

    subtotal = quantity * products[sku]["price"]

    products[sku]["quantity"] -= quantity

    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Remaining Quantity: {products[sku]['quantity']}")


def inventory_report():

    if not products:
        print("No products available")
        return

    for sku, product in products.items():

        print("\n-------------------")
        print(f"SKU: {sku}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Price: ${product['price']:.2f}")
        print(f"Quantity: {product['quantity']}")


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
        print("Goodbye")
        break

    else:
        print("Invalid menu choice")