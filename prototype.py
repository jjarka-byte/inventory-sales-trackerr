# Jacob Arkaah

# Final Project

def validate_text(value):
    return value != ""


def validate_price(price):
    return price > 0


def validate_inventory(quantity):
    return quantity >= 0


def validate_transaction_quantity(quantity):
    return quantity > 0

product_name = "Notebook"
price = 2.50
quantity = 20

sale_quantity = 4

subtotal = price * sale_quantity
remaining_quantity = quantity - sale_quantity

print(f"Product: {product_name}")
print(f"Sale Quantity: {sale_quantity}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Remaining Quantity: {remaining_quantity}")