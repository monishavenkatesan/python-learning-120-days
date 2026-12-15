
import requests

response = requests.get(
    "https://dummyjson.com/products"
)

data = response.json()

products = data["products"]

for product in products[:5]:
    print("Product:", product["title"])
    print("Price:", product["price"])
    print("Category:", product["category"])
    print("-------------------")
