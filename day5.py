products = ["Face Wash", "Shampoo", "Aloe Gel",
            "Hair Oil", "Soap"]

stocks = [10, 0, 5, 8, 0]

for product, stock in zip(products, stocks):

    print("Product:", product)

    if stock == 0:
        print("Status: Out of Stock")

    else:
        print("Stock:", stock)

    print("----------------")
