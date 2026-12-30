
sales_data = [
    {"product": "Laptop", "category": "Electronics", "price": 45000, "quantity": 3},
    {"product": "Mouse", "category": "Accessories", "price": 800, "quantity": 15},
    {"product": "Keyboard", "category": "Accessories", "price": 1500, "quantity": 10},
    {"product": "Monitor", "category": "Electronics", "price": 12000, "quantity": 4},
    {"product": "Headphones", "category": "Electronics", "price": 2500, "quantity": 8}
]


# Function 1: Calculate revenue of one product
def calculate_revenue(item):
    return item["price"] * item["quantity"]


# Function 2: Analyze total and average revenue
def analyze_sales(data):
    total_revenue = 0

    for item in data:
        revenue = calculate_revenue(item)
        total_revenue += revenue

    average_revenue = total_revenue / len(data)

    return total_revenue, average_revenue


# Display individual product revenue
print("----- PRODUCT-WISE REVENUE -----")

for item in sales_data:
    revenue = calculate_revenue(item)
    print(item["product"], ":", revenue)


# Calculate total and average revenue
total, average = analyze_sales(sales_data)

print("\n----- SALES SUMMARY -----")
print("Total Revenue:", total)
print("Average Revenue:", average)


# Find highest revenue product
highest_revenue = 0
highest_product = ""

for item in sales_data:
    revenue = calculate_revenue(item)

    if revenue > highest_revenue:
        highest_revenue = revenue
        highest_product = item["product"]

print("Highest Revenue Product:", highest_product)
print("Highest Revenue:", highest_revenue)


# Category-wise revenue
category_revenue = {}

for item in sales_data:
    category = item["category"]
    revenue = calculate_revenue(item)

    if category not in category_revenue:
        category_revenue[category] = revenue
    else:
        category_revenue[category] += revenue

print("\n----- CATEGORY-WISE REVENUE -----")
print(category_revenue)


# Count products with revenue above ₹10,000
count = 0

for item in sales_data:
    revenue = calculate_revenue(item)

    if revenue > 10000:
        count += 1

print("\nProducts with revenue above 10000:", count)
