
import numpy as np

# Monthly Sales Performance Analyzer

# Dataset: Rows represent months, columns represent products
sales = np.array([
    [12000, 15000, 18000, 20000],
    [14000, 17000, 19000, 22000],
    [10000, 16000, 21000, 25000],
    [18000, 20000, 23000, 27000]
])

# 1. Total sales for each month
monthly_sales = np.sum(sales, axis=1)
print("Total sales for each month:", monthly_sales)

# 2. Total sales for each product
product_sales = np.sum(sales, axis=0)
print("Total sales for each product:", product_sales)

# 3. Average sales of the complete dataset
average_sales = np.mean(sales)
print("Average sales:", average_sales)

# 4. Highest and lowest individual sales
highest_sales = np.max(sales)
lowest_sales = np.min(sales)

print("Highest sale:", highest_sales)
print("Lowest sale:", lowest_sales)

# 5. Product with the highest total sales
highest_product_index = np.argmax(product_sales)
print("Product with highest sales: Product", highest_product_index + 1)
print("Highest product sales:", product_sales[highest_product_index])

# 6. All individual sales greater than ₹20,000
high_sales = sales[sales > 20000]
print("Sales greater than 20000:", high_sales)

# 7. Month with the highest total revenue
highest_month_index = np.argmax(monthly_sales)

print("Month with highest revenue: Month", highest_month_index + 1)
print("Highest monthly revenue:", monthly_sales[highest_month_index])
