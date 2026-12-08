# Jacob Arkaah

# Final reports


def inventory_report(products):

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


def low_stock_report(products):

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


def sales_history_report(sales_history):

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