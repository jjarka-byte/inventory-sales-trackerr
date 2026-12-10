# Running the Project

1. Clone the repository.
2. Open the project in PyCharm.
3. Create and activate a virtual environment.
4. Run src/main.py.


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

---------------------

# Product Fields

SKU - Unique product identifier

Name - Product name

Category - Product category

Unit Price - Price of one product

Quantity - Current amount in inventory

Low-Stock Threshold - Quantity level that indicates low stock

Active Status - Indicates whether a product is active or inactive

---------------------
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

---------------------
# Restock State Trace

Before Restock

Product: Notebook
Quantity: 20

Restock Amount: 10

Calculation

20 + 10 = 30

After Restock

Quantity: 30

---------------------
# Sale State Trace

Before Sale

Product: Notebook
Quantity: 20

Sale Quantity: 4

Calculation

20 - 4 = 16

After Sale

Quantity: 16

---------------------
# Expected Output

Inventory Line

P100, Notebook, Office, $2.50, Qty: 20

Sales Receipt Line

4 x Notebook at $2.50 = $10.00

---------------------
# Week 4
- Valid Sale: Sell 4 of 20 - Accepted ($10.00), Qty: 16
- Duplicate SKU: P100 - Rejected, Qty: 20
- Blank Name: "   " - Rejected, Qty: 20
- Oversell: Sell 50 of 16 - Rejected, Qty: 16

---------------------
# Week 5 

Add Product

Input sku
Input name
Input category
Input price
Input quantity

If sku already exists
Display error
Stop

Add product

Display success message 

Restock Product

Input sku

Find product

Input restock quantity

If restock quantity <= 0
Display error
Stop

Add quantity

Display updated quantity

Record Sale

Input sku

Find product

Input sale quantity


If sale quantity > inventory
Display oversell error
Stop

subtotal = sale quantity * price

quantity = quantity - sale quantity

Display subtotal
Display remaining quantity

Inventory Report

For each product

Display product information

End For

---------------------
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

-----------------
# Menu MOck-up

1. Add Product
2. Find Product by SKU
3. Restock Product
4. Record Sale
5. Inventory Report
6. Save Data
7. Load Data
8. Quit

--------------------------
# Week 7 Test Log

Test 1
Input: " p100 "
Expected: P100
Actual: Passed

Test 2
Input: "note"
Expected: Notebook returned
Actual: Passed

Test 3
Input: "NOTE"
Expected: Notebook returned
Actual: Passed

Test 4
Input: Product price $2.5

Expected: Display as $2.50
Actual: Passed
-------------------------
# Week 8 Test Log

Test 1
Added five products
Expected: Inventory Report shows five products
Actual: Passed

Test 2
Recorded three sales
Expected: Sales History Report shows three sales
Actual: Passed

Test 3
Updated a product price
Expected: Product updated and sales history preserved
Actual: Passed

Test 4
Low Stock Report
Expected: Display products with low inventory
Actual: Passed

----------------
# Week 9 UML Diagram 

 Product
-------------
sku                     
name                      
category                  
price                     
quantity                  
low_stock 
--------------
restock()                 
sell()                    
is_low_stock()            
__str__() 

# Week 9 Test Log

Test 1
Create Product with quantity = -5

Expected:
Quantity cannot be negative

Actual:
Passed

Test 2
Product quantity = 3
Low Stock Threshold = 5

Expected:
is_low_stock() returns True

Actual:
Passed

Test 3
Restock Product

Expected:
Quantity increases

Actual:
Passed

Test 4
Oversell Product

Expected:
Oversell rejected

Actual:
Passed
-------------

# Week 10 Test Log

Test 1
Valid Product Creation

Expected:
Quantity = 20

Actual:
Passed

Test 2
Restock Product

Expected:
Quantity increases from 20 to 30

Actual:
Passed

Test 3
Valid Sale

Expected:
Quantity decreases from 30 to 25

Actual:
Passed

Test 4
Normal Stock Check

Expected:
False

Actual:
Passed

Test 5
Low Stock Check

Expected:
True

Actual:
Passed

Test 6
Negative Quantity

Expected:
ValueError raised

Actual:
Passed

Test 7
Oversell Attempt

Expected:
ValueError raised

Actual:
Passed

Test 8
Oversell Preserves Quantity

Expected:
Quantity unchanged after failed sale

Actual:
Passed

Test Suite Result

Expected:
All tests passed.

Actual:
All tests passed.

Test 9
Restock Zero

Expected:
ValueError raised

Actual:
Passed

-------------------------
# Week 11


- Moved Product class into models.py
- Created inventory.py
  - add_product()
  - find_product_by_sku()
  - search_product_name()
  - restock_product()
  - record_sale()
- Created reports.py
  - inventory_report()
  - low_stock_report()
  - sales_history_report()
- Created storage.py placeholder for future save/load features
- Added main guard using if __name__ == "__main__":
- Confirmed automated tests still pass
- Confirmed menu system still works after integration


-------------------------
# Week 12

- Added JSON persistence such as save_data, load_products, load_sales, in storage.py
- Created data/products.json and data/sales.json
- Reorganized source files into src/ and configured .gitignore for pycache, venv, and idea
- Committed and pushed Week 12 changes to GitHub

Test 1

Saved products and sales to JSON files.

Expected:
Data written to products.json and sales.json

Actual:
Passed


Test 2

Exited and restarted the program.

Expected:
Products and sales loaded from saved JSON files

Actual:
Passed


Test 3

Verified inventory and sales totals after reload.

Expected:
Inventory quantities and sales totals match values before exit

Actual:
Passed


-------------------------
# Week 13

- Added transaction base class and Sale and Restock subclasses in models.py using super().__init__()
- Implemented polymorphic, format_summary(), for Sale and Restock
- Updated inventory.py to record Sale and Restock transactions and added transaction_history_report() in reports.py (menu option 13)
- Verified acceptance check displaying both a Sale and a Restock through the shared transaction interface

# Week 13 Acceptance Check

Test 1

Recorded one Sale transaction and one Restock transaction.

Expected:
Both transactions displayed through the shared transaction interface using format_summary().

Actual:
Passed
----------------------------

# Week 14

- Added recursive helper total_transaction_quantities() in reports.py and verified it matches the standard total.
- Cleaned up duplicate validation prompts and improved error messages in inventory.py.
- Hardened storage.py against malformed JSON and invalid rows.
- Tested blank inputs, negative quantities, malformed JSON, and invalid rows.

# Week 14 Test Log

Test 1
Negative product quantity (-5)
Expected: ValueError raised
Actual: Passed

Test 2
Blank required input
Expected: Rejected cleanly
Actual: Passed

Test 3
Malformed JSON file
Expected: Warning shown; existing data preserved
Actual: Passed

Test 4
Invalid data rows
Expected: Handled safely without crashing
Actual: Passed

Test 5
Recursive transaction quantity total
Expected: Matches standard report total
Actual: Passed

-----------------------------

# Week 15

# Week 15 Test Summary

Test 1
Normal Sale
Expected: Quantity decreases and subtotal is calculated
Actual: Passed

Test 2
Oversell Attempt
Expected: Sale rejected and quantity unchanged
Actual: Passed

Test 3
Duplicate SKU
Expected: Product rejected
Actual: Passed

Test 4
Blank Product Name
Expected: Product rejected
Actual: Passed

Test 5
Low Stock Check
Expected: Product appears in low-stock report
Actual: Passed

Test 6
Product Search
Expected: Partial name search returns matching product
Actual: Passed

Test 7
Restock Product
Expected: Quantity increases
Actual: Passed

Test 8
Update Product
Expected: Product updated without affecting sales history
Actual: Passed

Test 9
Save Data
Expected: JSON files created
Actual: Passed

Test 10
Load Data
Expected: Data restored from JSON files
Actual: Passed

Test 11
Malformed JSON
Expected: Existing data preserved
Actual: Passed

Test 12
Recursive Transaction Total
Expected: Matches standard total
Actual: Passed

- Completed inventory report
- Completed low-stock report
- Completed sales history report
- Added total revenue reporting
- Added units sold reporting
- Added sales by product reporting
- Added sales by category reporting
- Added best-selling product report
- Documented tie rule for best-selling product

# Week 15 Acceptance Check

Test 1

Generated Sales Summary Report.

Expected:
Display sales by product, sales by category, best-selling product, and tie rule.

Actual:
Passed


-----------------
# Week 16

- Verified project runs correctly from the src directory
- Confirmed JSON data loads and saves correctly
- Reviewed repository structure and documentation
- Verified all reports and menu options function correctly
- Prepared project for final submission
- Confirmed only synthetic data is used
