#Jacob Arkaah

# Final Project

from models import Product, Sale, Restock


def add_product(products):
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

    try:
        products[sku] = Product(
            sku,
            name,
            category,
            price,
            quantity,
            low_stock
        )
        print("Product added successfully")
    except ValueError as error:
        print(error)


def find_product_by_sku(products):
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


def search_product_name(products):
    search_text = input("Enter product name: ").strip().lower()

    found = False

    for sku, product in products.items():
        if search_text in product.name.lower():
            print(f"SKU: {product.sku}")
            print(f"Name: {product.name}")
            print(f"Category: {product.category}")
            print(f"Price: ${product.price:.2f}")
            print(f"Quantity: {product.quantity}")
            found = True

    if not found:
        print("No matching products found")


def restock_product(products, transactions=None):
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
        if transactions is not None:
            tx_id = f"TX-{len(transactions) + 1:04d}"
            restock_tx = Restock(
                transaction_id=tx_id,
                sku=products[sku].sku,
                product_name=products[sku].name,
                quantity=amount,
                unit_cost=products[sku].price
            )
            transactions.append(restock_tx)
        print("Inventory updated")
    except ValueError as error:
        print(error)


def record_sale(products, sales_history, transactions=None):
    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    try:
        quantity = int(input("Enter sale quantity: "))
    except ValueError:
        print("Invalid numeric input")
        return

    unit_price = products[sku].price

    try:
        products[sku].sell(quantity)
    except ValueError as error:
        print(error)
        return

    subtotal = round(quantity * unit_price, 2)

    sale = {
        "sku": sku,
        "name": products[sku].name,
        "quantity": quantity,
        "subtotal": subtotal
    }

    sales_history.append(sale)

    if transactions is not None:
        tx_id = f"TX-{len(transactions) + 1:04d}"
        sale_tx = Sale(
            transaction_id=tx_id,
            sku=sku,
            product_name=products[sku].name,
            quantity=quantity,
            unit_price=unit_price
        )
        transactions.append(sale_tx)

    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Remaining Quantity: {products[sku].quantity}")


def update_product(products):
    sku = input("Enter SKU: ").strip().upper()

    if sku not in products:
        print("Product not found")
        return

    product = products[sku]

    print("Leave blank to keep current value.")

    name = input(f"Name ({product.name}): ").strip()
    category = input(f"Category ({product.category}): ").strip()
    price = input(f"Price ({product.price:.2f}): ").strip()

    if price:
        try:
            new_price = float(price)
            if new_price <= 0:
                print("Price must be positive")
                return
            product.price = new_price
        except ValueError:
            print("Invalid numeric input")
            return

    if name:
        product.name = name

    if category:
        product.category = category