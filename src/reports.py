# Jacob Arkaah

# Final Project


def inventory_report(products):

    if not products:
        print("No products available")
        return

    print("Inventory Report =====")

    for sku, product in products.items():

        print(f"SKU: {sku}")
        print(f"Name: {product.name}")
        print(f"Category: {product.category}")
        print(f"Price: ${product.price:.2f}")
        print(f"Quantity: {product.quantity}")
        print(f"Low Stock Threshold: {product.low_stock}")


def low_stock_report(products):

    found = False

    print("Low Stock Report")

    for sku, product in products.items():

        if product.is_low_stock():

            print("\n-------------------")
            print(f"SKU: {product.sku}")
            print(f"Name: {product.name}")
            print(f"Quantity: {product.quantity}")

            found = True

    if not found:
        print("No low-stock products")


def sales_history_report(sales_history):

    if not sales_history:
        print("No sales recorded")
        return

    print("Sales History Report")

    for sale in sales_history:

        print(
            f"{sale['sku']} | "
            f"{sale['name']} | "
            f"Qty: {sale['quantity']} | "
            f"Subtotal: ${sale['subtotal']:.2f}"
        )


def total_transaction_quantities(transactions, index=0):
    # Base case
    # Recursive case
    if index >= len(transactions):
        return 0
    return int(transactions[index].quantity) + total_transaction_quantities(transactions, index + 1)


def transaction_history_report(transactions):

    if not transactions:
        print("No transactions recorded")
        return 0, 0

    print("Transaction History Report")

    standard_total = 0
    for tx in transactions:
        print(tx.format_summary())
        standard_total += int(tx.quantity)

    recursive_total = total_transaction_quantities(transactions)
    print(f"Total Transaction Quantity: {standard_total}")
    return standard_total, recursive_total