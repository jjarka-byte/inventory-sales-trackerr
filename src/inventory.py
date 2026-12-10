#Jacob Arkaah

# Final Project

from models import Product, Sale, Restock


def _prompt_existing_product(products):
    sku = input("Enter SKU: ").strip().upper()
    if not sku:
        print("SKU cannot be blank")
        return None
    if sku not in products:
        print(f"Product not found for SKU '{sku}'")
        return None
    return products[sku]


def _prompt_positive_int(prompt_text, label):
    try:
        value = int(input(prompt_text))
    except ValueError:
        print(f"{label} must be a whole number")
        return None
    if value <= 0:
        print(f"{label} must be greater than 0")
        return None
    return value


def _next_tx_id(transactions):
    return f"TX-{len(transactions) + 1:04d}"


def add_product(products):
    sku = input("Enter SKU: ").strip().upper()
    if not sku:
        print("SKU cannot be blank")
        return
    if sku in products:
        print(f"Duplicate SKU rejected: '{sku}' already exists")
        return

    name = input("Enter Product Name: ").strip()
    category = input("Enter Category: ").strip()

    try:
        price = float(input("Enter Unit Price: "))
        quantity = int(input("Enter Quantity: "))
        low_stock = int(input("Enter Low Stock Threshold: "))
    except ValueError:
        print("Invalid numeric input: enter numbers for price, quantity, and low-stock threshold")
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
        print(f"Could not add product: {error}")


def find_product_by_sku(products):
    product = _prompt_existing_product(products)
    if product is None:
        return
    assert product is not None

    print(f"SKU: {product.sku}")
    print(f"Name: {product.name}")
    print(f"Category: {product.category}")
    print(f"Price: ${product.price:.2f}")
    print(f"Quantity: {product.quantity}")
    print(f"Low Stock Threshold: {product.low_stock}")
    print(f"Active: {product.active}")


def search_product_name(products):
    search_text = input("Enter product name: ").strip().lower()
    if not search_text:
        print("Search text cannot be blank")
        return

    found = False

    for _, product in products.items():
        if search_text in product.name.lower():
            print(f"SKU: {product.sku}")
            print(f"Name: {product.name}")
            print(f"Category: {product.category}")
            print(f"Price: ${product.price:.2f}")
            print(f"Quantity: {product.quantity}")
            print(f"Active: {product.active}")
            found = True

    if not found:
        print(f"No matching products found for '{search_text}'")


def restock_product(products, transactions=None):
    product = _prompt_existing_product(products)
    if product is None:
        return
    assert product is not None

    amount = _prompt_positive_int("Enter restock quantity: ", "Restock quantity")
    if amount is None:
        return

    try:
        product.restock(amount)
        if transactions is not None:
            restock_tx = Restock(
                transaction_id=_next_tx_id(transactions),
                sku=product.sku,
                product_name=product.name,
                quantity=amount,
                unit_cost=product.price
            )
            transactions.append(restock_tx)
        print("Inventory updated")
    except ValueError as error:
        print(f"Restock failed: {error}")


def record_sale(products, sales_history, transactions=None):
    product = _prompt_existing_product(products)
    if product is None:
        return
    assert product is not None

    quantity = _prompt_positive_int("Enter sale quantity: ", "Sale quantity")
    if quantity is None:
        return

    unit_price = product.price

    try:
        product.sell(quantity)
    except ValueError as error:
        print(f"Sale failed: {error}")
        return

    subtotal = round(quantity * unit_price, 2)

    sale = {
        "sku": product.sku,
        "name": product.name,
        "quantity": quantity,
        "subtotal": subtotal
    }

    sales_history.append(sale)

    if transactions is not None:
        sale_tx = Sale(
            transaction_id=_next_tx_id(transactions),
            sku=product.sku,
            product_name=product.name,
            quantity=quantity,
            unit_price=unit_price
        )
        transactions.append(sale_tx)

    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Remaining Quantity: {product.quantity}")


def update_product(products):
    product = _prompt_existing_product(products)
    if product is None:
        return
    assert product is not None

    print("Leave blank to keep current value.")

    name = input(f"Name ({product.name}): ").strip()
    category = input(f"Category ({product.category}): ").strip()
    price = input(f"Price ({product.price:.2f}): ").strip()

    if price:
        try:
            new_price = float(price)
            if new_price <= 0:
                print("Price must be greater than 0")
                return
            product.price = new_price
        except ValueError:
            print("Price must be a valid number")
            return

    if name:
        product.name = name

    if category:
        product.category = category

    print("Product updated successfully")


def deactivate_product(products):
    product = _prompt_existing_product(products)
    if product is None:
        return
    assert product is not None

    try:
        product.deactivate()
        print(f"Product '{product.sku}' deactivated")
    except ValueError as error:
        print(f"Could not deactivate product: {error}")