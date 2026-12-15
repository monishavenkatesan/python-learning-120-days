import json
ai_output = {
    "description": "A handmade soap for your daily skincare routine.",
    "price": 120,
    "call_to_action": "Message us to order"
}

output_json = json.dumps(ai_output, indent=4)

print(output_json)

response = json.loads(output_json)

print("Description:", response["description"])
print("Price:", response["price"])
print("CTA:", response["call_to_action"])