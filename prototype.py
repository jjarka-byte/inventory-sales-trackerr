# Jacob Arkaah

# Final Project

def validate_text(value):
    return bool(value.strip())


def validate_price(price):
    return price > 0


def validate_inventory(quantity):
    return quantity >= 0


def validate_transaction_quantity(quantity):
    return quantity > 0


sku = "P100"
existing_sku = "P100"

product_name = "Notebook"
category = "Supplies"
price = 2.50
quantity = 20


if sku == existing_sku:
    print("Duplicate SKU rejected")
    print(f"Remaining Quantity: {quantity}")
else:
    print("SKU accepted")


blank_name = "   "
if not validate_text(blank_name):
    print("Blank name rejected")
    print(f"Remaining Quantity: {quantity}")
else:
    print("Name accepted")


sale_quantity = 4
if not validate_transaction_quantity(sale_quantity):
    print("Sale rejected: quantity must be greater than 0")
elif sale_quantity > quantity:
    print("Sale rejected: oversell attempt")
    print(f"Remaining Quantity: {quantity}")
else:
    subtotal = price * sale_quantity
    quantity = quantity - sale_quantity
    print(f"Product: {product_name}")
    print(f"Sale Quantity: {sale_quantity}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Remaining Quantity: {quantity}")

oversell_quantity = 50
if not validate_transaction_quantity(oversell_quantity):
    print("Sale rejected: quantity must be greater than 0")
elif oversell_quantity > quantity:
    print("Oversell rejected")
    print(f"Remaining Quantity: {quantity}")
else:
    subtotal = price * oversell_quantity
    quantity = quantity - oversell_quantity
    print(f"Remaining Quantity: {quantity}")