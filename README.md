# Inventory and Sales Tracker

# Store Scenario

Small retail store inventory and sales tracking system.

# Individual Work Plan

- Create inventory features
- Record sales
- Generate reports
- Save and load data

# Expected Menu Actions

- Add Product
- Restock Product
- Record Sale
- View Reports
- Save Data
- Load Data
- Quit

# Definition of Done

The project is complete when products, inventory, sales, reports, and data saving/loading work correctly.



# Product Fields

SKU - Unique product identifier

Name - Product name

Category - Product category

Unit Price - Price of one product

Quantity - Current amount in inventory

Low-Stock Threshold - Quantity level that indicates low stock

Active Status - Indicates whether a product is active or inactive

# Sample Products

SKU: P100
Name: Notebook
Category: Office
Unit Price: $2.50
Quantity: 20
Low-Stock Threshold: 5
Active Status: True

SKU: P101
Name: Pen
Category: Office
Unit Price: $1.25
Quantity: 30
Low-Stock Threshold: 10
Active Status: True

SKU: P102
Name: Stapler
Category: Office
Unit Price: $8.99
Quantity: 10
Low-Stock Threshold: 3
Active Status: True


# Restock State Trace

Before Restock

Product: Notebook
Quantity: 20

Restock Amount: 10

Calculation

20 + 10 = 30

After Restock

Quantity: 30


# Sale State Trace

Before Sale

Product: Notebook
Quantity: 20

Sale Quantity: 4

Calculation

20 - 4 = 16

After Sale

Quantity: 16


# Expected Output

Inventory Line

P100, Notebook, Office, $2.50, Qty: 20

Sales Receipt Line

4 x Notebook at $2.50 = $10.00


# Week 4
- Valid Sale: Sell 4 of 20 - Accepted ($10.00), Qty: 16
- Duplicate SKU: P100 - Rejected, Qty: 20
- Blank Name: "   " - Rejected, Qty: 20
- Oversell: Sell 50 of 16 - Rejected, Qty: 16


# Week 5 

Add Product

INPUT sku
INPUT name
INPUT category
INPUT price
INPUT quantity

IF sku already exists
    DISPLAY error
    STOP

ADD product

DISPLAY success message 

Restock Product

INPUT sku

FIND product

INPUT restock quantity

IF restock quantity <= 0
    DISPLAY error
    STOP

ADD quantity

DISPLAY updated quantity

Record Sale

INPUT sku

FIND product

INPUT sale quantity

IF sale quantity > inventory
    DISPLAY oversell error
    STOP

subtotal = sale quantity * price

quantity = quantity - sale quantity

DISPLAY subtotal
DISPLAY remaining quantity

Inventory Report

FOR each product

DISPLAY product information

END FOR

# Workflow Decomposition

Functions

validate_text()
validate_price()
validate_inventory()
validate_transaction_quantity()

add_product()
find_product_by_sku()
restock_product()
record_sale()
inventory_report()
display_menu()

# Menu 

1. Add Product
2. Find Product by SKU
3. Restock Product
4. Record Sale
5. Inventory Report
6. Save Data
7. Load Data
8. Quit