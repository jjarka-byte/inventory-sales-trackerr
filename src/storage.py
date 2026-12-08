# Jacob Akraah

# Final Project

# Storage module placeholder
# Future save/ load functions


import json
from pathlib import Path
from models import Product

DATA_DIR = Path(__file__).parent.parent / "data"
PRODUCTS_FILE = DATA_DIR / "products.json"
SALES_FILE = DATA_DIR / "sales.json"


def save_data(products, sales_history, products_path=PRODUCTS_FILE, sales_path=SALES_FILE):
    products_path.parent.mkdir(parents=True, exist_ok=True)

    products_data = {}
    for sku, product in products.items():
        products_data[sku] = product.to_dict()

    with open(products_path, "w", encoding="utf-8") as f:
        json.dump(products_data, f, indent=2)

    with open(sales_path, "w", encoding="utf-8") as f:
        json.dump(sales_history, f, indent=2)


def load_products(current_products, products_path=PRODUCTS_FILE):
    if not products_path.exists():
        print(f"No products file found at {products_path}. Starting with empty inventory.")
        return {}

    try:
        with open(products_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except json.JSONDecodeError as error:
        print(f"Malformed JSON in {products_path} (line {error.lineno}). Keeping current inventory.")
        return current_products

    if not isinstance(raw_data, dict):
        print(f"Invalid format in {products_path}. Keeping current inventory.")
        return current_products

    loaded_products = {}
    required_keys = {"sku", "name", "category", "price", "quantity", "low_stock"}

    for sku, item in raw_data.items():
        if not isinstance(item, dict) or not required_keys.issubset(item.keys()):
            print(f"Incomplete product record for '{sku}'. Keeping current inventory.")
            return current_products

        try:
            product = Product(
                item["sku"],
                item["name"],
                item["category"],
                item["price"],
                item["quantity"],
                item["low_stock"]
            )
            loaded_products[product.sku] = product
        except (ValueError, TypeError) as error:
            print(f"Invalid product data for '{sku}': {error}. Keeping current inventory.")
            return current_products

    return loaded_products


def load_sales(current_sales, sales_path=SALES_FILE):
    if not sales_path.exists():
        print(f"No sales file found at {sales_path}. Starting with empty sales history.")
        return []

    try:
        with open(sales_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except json.JSONDecodeError as error:
        print(f"Malformed JSON in {sales_path} (line {error.lineno}). Keeping current sales history.")
        return current_sales

    if not isinstance(raw_data, list):
        print(f"Invalid format in {sales_path}. Keeping current sales history.")
        return current_sales

    loaded_sales = []
    required_keys = {"sku", "name", "quantity", "subtotal"}

    for index, sale in enumerate(raw_data):
        if not isinstance(sale, dict) or not required_keys.issubset(sale.keys()):
            print(f"Incomplete sale record at index {index}. Keeping current sales history.")
            return current_sales

        try:
            quantity = int(sale["quantity"])
            subtotal = float(sale["subtotal"])
            if not str(sale["sku"]).strip() or quantity <= 0 or subtotal < 0:
                raise ValueError("Invalid sale values")

            loaded_sales.append({
                "sku": str(sale["sku"]).strip().upper(),
                "name": str(sale["name"]).strip(),
                "quantity": quantity,
                "subtotal": subtotal
            })
        except (ValueError, TypeError) as error:
            print(f"Invalid sale record at index {index}: {error}. Keeping current sales history.")
            return current_sales

    return loaded_sales