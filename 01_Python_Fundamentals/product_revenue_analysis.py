
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
prices = [45000, 800, 1500, 12000, 2500]
quantities = [3, 15, 10, 4, 8]

revenues = []
total_revenue = 0
highest_revenue = 0
highest_product = ""
count = 0

# Calculate revenue for each product
for product, price, quantity in zip(products, prices, quantities):
    revenue = price * quantity
    revenues.append(revenue)

    print(product, "Revenue: ₹", revenue)

    total_revenue += revenue

    if revenue > highest_revenue:
        highest_revenue = revenue
        highest_product = product

# Calculate average revenue
average_revenue = total_revenue / len(products)

# Count products above ₹10,000
for revenue in revenues:
    if revenue > 10000:
        count += 1

print("\nTotal Company Revenue: ₹", total_revenue)
print("Highest Revenue Product:", highest_product)
print("Highest Revenue: ₹", highest_revenue)
print("Average Revenue: ₹", average_revenue)
print("Products above ₹10,000:", count)
