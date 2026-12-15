products = [
    "Goat Milk Soap - 120",
    "Rice Milk Soap - 140",
    "Face Wash - 110",
    "Shampoo - 110"
]

with open("products.txt", "w") as file:
    for product in products:
        file.write(product + "\n")

print("Products saved successfully!")
with open("products.txt", "r") as file:
    products = file.readlines()

for product in products:
    print(product.strip())