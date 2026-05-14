import json

# Function to check stock levels
def check_stock(items):
    healthy = []
    low_stock = []

    for item in items:
        if item["qty"] < item["reorder_at"]:
            low_stock.append(item)
        else:
            healthy.append(item)

    return healthy, low_stock



try:
    # Step 1: Read JSON file
    with open("exercise_01_inventory.json", "r") as file:
        items = json.load(file)

    # Step 2: Check stock
    healthy, low_stock = check_stock(items)

    # Step 3: Print report
    print("\n Inventory Report\n")

    print("Healthy Stock:")
    for item in healthy:
        print(f"{item['item']}: {item['qty']} units")

    print("\n Low Stock:")
    for item in low_stock:
        print(f"{item['item']}: {item['qty']} units (reorder at {item['reorder_at']})")

    # Step 4: Write low-stock items to alerts.json
    with open("alerts.json", "w") as alert_file:
        json.dump(low_stock, alert_file, indent=4)

    print("\n Low stock items saved to alerts.json")

#  Handle missing file
except FileNotFoundError:
    print("Error: exercise_01_inventory.json file not found!")