
import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)

print("Status:", response.status_code)

data = response.json()

print("Title:", data["title"])
print("Body:", data["body"])
