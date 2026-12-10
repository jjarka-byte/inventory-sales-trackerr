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
        print(f"Active: {product.active}")


def low_stock_report(products):

    found = False

    print("Low Stock Report")

    for sku, product in products.items():

        if product.is_low_stock():

            print("-------------------")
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

    total_units = 0
    total_revenue = 0.0

    for sale in sales_history:
        qty = int(sale["quantity"])
        subtotal = float(sale["subtotal"])
        total_units += qty
        total_revenue += subtotal

        print(
            f"{sale['sku']} | "
            f"{sale['name']} | "
            f"Qty: {qty} | "
            f"Subtotal: ${subtotal:.2f}"
        )

    print(f"Total Units Sold: {total_units}")
    print(f"Total Revenue: ${total_revenue:.2f}")


def sales_summary_reports(sales_history, products=None):

    if not sales_history:
        print("No sales data for product, category, or best-seller summary")
        return

    # Tie rule: highest units sold first; ties broken by highest revenue, then SKU ascending.
    by_sku = {}

    for sale in sales_history:
        sku = str(sale["sku"]).strip().upper()
        qty = int(sale["quantity"])
        subtotal = float(sale["subtotal"])
        name = sale.get("name")
        if not name and products and sku in products:
            name = products[sku].name
        name = name or sku

        category = sale.get("category")
        if not category and products and sku in products:
            category = products[sku].category
        category = str(category).strip().title() if category and str(category).strip() else "Uncategorized"

        if sku not in by_sku:
            by_sku[sku] = {
                "sku": sku,
                "name": name,
                "category": category,
                "units": 0,
                "revenue": 0.0,
            }

        by_sku[sku]["units"] += qty
        by_sku[sku]["revenue"] += subtotal

    print("Sales by Product")
    for sku in sorted(by_sku.keys()):
        item = by_sku[sku]
        print(f"{item['sku']} ({item['name']}): {item['units']} units | ${item['revenue']:.2f}")

    by_category = {}
    for item in by_sku.values():
        cat = item["category"]
        if cat not in by_category:
            by_category[cat] = {"units": 0, "revenue": 0.0}
        by_category[cat]["units"] += item["units"]
        by_category[cat]["revenue"] += item["revenue"]

    print("Sales by Category")
    for cat in sorted(by_category.keys()):
        totals = by_category[cat]
        print(f"{cat}: {totals['units']} units | ${totals['revenue']:.2f}")

    best = max(
        by_sku.values(),
        key=lambda item: (item["units"], item["revenue"], [-ord(c) for c in item["sku"]]),
    )
    print(
        f"Best-Selling Product: {best['name']} ({best['sku']}) — "
        f"{best['units']} units sold, ${best['revenue']:.2f} revenue"
    )
    print("Tie Rule: Highest units sold first, then highest revenue, then SKU ascending.")


def total_transaction_quantities(transactions, index=0):
    if index >= len(transactions):
        # Base case: reached the end of the list, so add 0.
        return 0
    # Recursive case: add current transaction quantity and recurse on the next index.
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