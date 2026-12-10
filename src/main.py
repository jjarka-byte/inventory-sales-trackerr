# Jacob Arkaah
# Final Project

from inventory import (
    add_product,
    find_product_by_sku,
    search_product_name,
    restock_product,
    record_sale,
    update_product,
    deactivate_product
)

from reports import (
    inventory_report,
    low_stock_report,
    sales_history_report,
    sales_summary_reports,
    transaction_history_report
)

from storage import (
    save_data,
    load_products,
    load_sales
)

products = {}
sales_history = []
transactions = []


def display_menu():
    print("Inventory and Sales Tracker")
    print("1. Add Product")
    print("2. Find Product by SKU")
    print("3. Search Product Name")
    print("4. Restock Product")
    print("5. Record Sale")
    print("6. Inventory Report")
    print("7. Low Stock Report")
    print("8. Sales History Report")
    print("9. Update Product")
    print("10. Save Data")
    print("11. Load Data")
    print("12. Quit")
    print("13. Transaction History Report")
    print("14. Sales Summary Report")
    print("15. Deactivate Product")


if __name__ == "__main__":

    products = load_products(products)
    sales_history = load_sales(sales_history)

    while True:

        display_menu()

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_product(products)

        elif choice == "2":
            find_product_by_sku(products)

        elif choice == "3":
            search_product_name(products)

        elif choice == "4":
            restock_product(products, transactions)

        elif choice == "5":
            record_sale(products, sales_history, transactions)

        elif choice == "6":
            inventory_report(products)

        elif choice == "7":
            low_stock_report(products)

        elif choice == "8":
            sales_history_report(sales_history)

        elif choice == "9":
            update_product(products)

        elif choice == "10":
            save_data(products, sales_history)
            print("Data saved successfully")

        elif choice == "11":
            products = load_products(products)
            sales_history = load_sales(sales_history)

        elif choice == "12":
            print("Goodbye")
            break

        elif choice == "13":
            transaction_history_report(transactions)

        elif choice == "14":
            sales_summary_reports(sales_history, products)

        elif choice == "15":
            deactivate_product(products)

        else:
            print("Invalid menu choice")