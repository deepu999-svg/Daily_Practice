# Format of each order tuple: (order_id, customer_name, item_name, quantity)
raw_orders = [
    (1001, "Asha", "Laptop", 1),
    (1002, "Ravi", "Mouse", 2),
    (1003, "Asha", "Keyboard", 1),
    (1004, "Kiran", "Monitor", 2),
    (1005, "Ravi", "Laptop", 1),
    (1006, "Meena", "Mouse", 5),
    (1007, "Kiran", "Webcam", 1),
]

# Current warehouse stock: {item_name: available_quantity}
inventory = {
    "Laptop": 2,
    "Mouse": 5,
    "Keyboard": 3,
    "Monitor": 1,
}

# --- YOUR TASKS ---

# TODO 1 (Set): Extract all unique customer names who placed an order.
unique_customers = set()
for orders in raw_orders:
    unique_customers.add(orders[1]) 



# TODO 2 (List & Tuple Unpacking): Loop through `raw_orders`.
# Unpack each tuple into (order_id, customer, item, qty).
# - If the item exists in `inventory` AND has enough stock:
#     1. Deduct `qty` from `inventory[item]`.
#     2. Append `order_id` to `fulfilled_orders`.
# - Otherwise:
#     1. Append `(order_id, item)` to `failed_orders`.
fulfilled_orders = []
updated_stock=inventory.copy()
failed_orders = []
for orders in raw_orders:
    order_id ,customer,item,qty=orders
    if item in updated_stock and updated_stock[item] >= qty:
        updated_stock[item] -= qty
        fulfilled_orders.append(order_id)
    else:
        failed_orders.append((order_id, item,qty))


# TODO 3 (Dictionary): Build a dictionary `customer_totals` mapping each
# customer name to the TOTAL number of items they successfully bought
# (ignore failed orders).
# Example: {"Asha": 2, "Ravi": 3, ...}
customer_totals = {}
for orders in raw_orders:
    order_id ,customer,item,qty=orders
    if order_id in fulfilled_orders:
        customer_totals[customer] = customer_totals.get(customer, 0) + qty




# TODO 4 (Set Operations): Find which items in `inventory` were NEVER ordered
# at all (even in failed orders).
never_ordered_items = set()
inventory_stock=set(inventory.keys())
ordered_items=set()
for orders in raw_orders:
    ordered_items.add(orders[2])
never_ordered_items = inventory_stock - ordered_items



# TODO 5 (Dict Comprehension): Create a dictionary `low_stock` containing only
# items from the updated `inventory` that have 1 or fewer units remaining.
low_stock = {item: qty for item, qty in updated_stock.items() if qty <= 1}




# --- VERIFICATION OUTPUT ---
print("1. Unique Customers:", unique_customers)
print("2a. Fulfilled Order IDs:", fulfilled_orders)
print("2b. Failed Orders:", failed_orders)
print("3. Items Bought per Customer:", customer_totals)
print("4. Never Ordered Items:", never_ordered_items)
print("5. Low Stock Alert:", low_stock)
