# Jacob Arkaah
# Final Project

from inventory import (
    add_product,
    find_product_by_sku,
    search_product_name,
    restock_product,
    record_sale
)

from reports import (
    inventory_report,
    low_stock_report,
    sales_history_report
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
    print("9. Quit")


if __name__ == "__main__":

    while True:

        display_menu()

        choice = input("Enter choice: ")

        if choice == "1":
            add_product(products)

        elif choice == "2":
            find_product_by_sku(products)

        elif choice == "3":
            search_product_name(products)

        elif choice == "4":
            restock_product(products)

        elif choice == "5":
            record_sale(products, sales_history)

        elif choice == "6":
            inventory_report(products)

        elif choice == "7":
            low_stock_report(products)

        elif choice == "8":
            sales_history_report(sales_history)

        elif choice == "9":
            print("Goodbye")
            break

        else:
            print("Invalid menu choice")