
import requests
import json

# Step 1: Fetch products
response = requests.get(
    "https://dummyjson.com/products"
)

data = response.json()

# Step 2: Select first 5 products
products = data["products"][:5]

# Step 3: Save products into JSON file
with open("products.json", "w") as file:
    json.dump(products, file, indent=4)

print("Products saved successfully!")

# Step 4: Read products from JSON file
with open("products.json", "r") as file:
    saved_products = json.load(file)

# Step 5: Display saved products
for product in saved_products:
    print(product["title"], product["price"])
    total = sum(product["price"] for product in saved_products)



total_products = len(saved_products)

avg = total / total_products

print("Total price:", total)
print("Total products:", total_products)
print("Average price:", avg)


