# Jacob Arkaah

# Final Project

products = {}


def display_menu():
    print("\nInventory and Sales Tracker")
    print("1. Add Product")
    print("2. Find Product")
    print("3. Restock Product")
    print("4. Record Sale")
    print("5. Quit")


def add_product():
    sku = input("Enter SKU: ")
    name = input("Enter Product Name: ")

    products[sku] = {
        "name": name,
        "quantity": 0
    }

    print("Product added.")


def find_product():
    sku = input("Enter SKU: ")

    if sku in products:
        print(products[sku])
    else:
        print("Product not found.")


def restock_product():
    sku = input("Enter SKU: ")

    if sku in products:
        amount = int(input("Restock Amount: "))
        products[sku]["quantity"] += amount
        print("Product restocked.")
    else:
        print("Product not found.")


def record_sale():
    sku = input("Enter SKU: ")

    if sku in products:
        amount = int(input("Sale Quantity: "))

        if amount > products[sku]["quantity"]:
            print("Sale rejected.")
        else:
            products[sku]["quantity"] -= amount
            print("Sale recorded.")
    else:
        print("Product not found.")


while True:
    display_menu()

    choice = input("Choose an option: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        find_product()

    elif choice == "3":
        restock_product()

    elif choice == "4":
        record_sale()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Option not available yet.")
