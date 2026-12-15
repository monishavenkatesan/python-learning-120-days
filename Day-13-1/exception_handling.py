
try:
    price = int(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    if price < 0 or quantity <= 0:
        raise ValueError("Invalid input")

    total = price * quantity

    print("Total amount:", total)

except ValueError:
    print("Please enter a valid price and quantity.")

finally:
    print("Order process completed.")
