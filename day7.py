product = {
    "name": "Goat Milk Soap",
    "price": 120,
    "stock": 3
}

print("Product:", product["name"])
print("Stock:", product["stock"])

if product["stock"] == 0:
    print("Out of Stock")
elif product["stock"] <= 5:
    print("Low Stock")
else:
    print("Available")

print("\nProduct Details:")

for key, value in product.items():
    print(key, ":", value)