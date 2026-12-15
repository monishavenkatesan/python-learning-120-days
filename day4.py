
product_name = input("Enter product name: ")
product_price = float(input("Enter product price: "))
stock = int(input("Enter stock quantity: "))

# Check stock status
if stock == 0:
    print(product_name, "is out of stock")
elif stock <= 5:
    print(product_name, "has low stock")
else:
    print(product_name, "is available")

# Check price category
if product_price > 200:
    print(product_name, "is a premium product")
else:
    print(product_name, "is a regular product")

# Calculate total stock value
total_stock_value = stock * product_price
print("Total stock value:", total_stock_value)
