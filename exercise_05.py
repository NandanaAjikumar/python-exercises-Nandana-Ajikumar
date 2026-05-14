import json

# Step 2: Function to compute revenue
def compute_revenue(sales):
    revenue_dict = {}

    for item in sales:
        product = item["product"]
        units = item["units_sold"]
        price = item["unit_price"]

        revenue = units * price
        revenue_dict[product] = revenue

    return revenue_dict


# Initialize file handles
input_file = None
report_file = None

try:
    # Step 1: Read JSON file (with UTF-8)
    input_file = open("exercise_05_sales_week.json", "r", encoding="utf-8")
    sales_data = json.load(input_file)

    # Step 2: Compute revenue
    revenue_data = compute_revenue(sales_data)

    # Step 3: Sort by revenue (highest first)
    sorted_data = sorted(revenue_data.items(), key=lambda x: x[1], reverse=True)

    # Step 4: Write report (with UTF-8)
    report_file = open("report.txt", "w", encoding="utf-8")

    total_revenue = 0

    report_file.write("Weekly Sales Report\n")
    report_file.write("----------------------------\n")

    for product, revenue in sorted_data:
        report_file.write(f"{product}: {revenue:.2f}\n")
        total_revenue += revenue

    report_file.write("\n")
    report_file.write(f"Total Revenue: {total_revenue:.2f}\n")

    print(" Report generated successfully: report.txt")

# Error handling
except FileNotFoundError:
    print("Error: JSON file not found!")
except json.JSONDecodeError:
    print(" Error: Invalid JSON format!")
except Exception as e:
    print(f"Unexpected Error: {e}")

# Bonus: ensure files are closed
finally:
    if input_file:
        input_file.close()
    if report_file:
        report_file.close()