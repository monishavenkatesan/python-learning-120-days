
# ======================================
# MOM'S TWIN BLISS
# PRODUCT INVENTORY & BILLING SYSTEM
# ======================================

# 1. CREATE PRODUCT CATALOGUE (Dictionary)

products = {
    "soap": {
        "price": 120,
        "stock": 8
    },
    "shampoo": {
        "price": 110,
        "stock": 10
    },
    "facewash": {
        "price": 110,
        "stock": 5
    },
    "ricesoap": {
        "price": 140,
        "stock": 4
    }
}


# 2. FUNCTION TO DISPLAY PRODUCTS

def display_products():

    print("\n----- PRODUCT CATALOGUE -----")

    for name, details in products.items():

        print("Product:", name)
        print("Price:", details["price"])
        print("Stock:", details["stock"])
        print("----------------------")


# 3. FUNCTION TO ADD A NEW PRODUCT

def add_product():

    name = input("Enter product name: ").lower()

    if name in products:
        print("Product already exists!")

    else:

        price = int(input("Enter price: "))
        stock = int(input("Enter stock: "))

        products[name] = {
            "price": price,
            "stock": stock
        }

        print("Product added successfully!")


# 4. FUNCTION TO UPDATE PRODUCT

def update_product():

    name = input("Enter product name: ").lower()

    if name in products:

        price = int(input("Enter new price: "))
        stock = int(input("Enter new stock: "))

        products[name]["price"] = price
        products[name]["stock"] = stock

        print("Product updated successfully!")

    else:
        print("Product not found!")


# 5. FUNCTION TO DELETE PRODUCT

def delete_product():

    name = input("Enter product name to delete: ").lower()

    if name in products:

        del products[name]

        print("Product deleted successfully!")

    else:
        print("Product not found!")


# 6. SHOPPING BILL CALCULATOR

def calculate_bill():

    total = 0

    print("\n----- CUSTOMER BILL -----")

    while True:

        name = input("Enter product name (or done): ").lower()

        if name == "done":
            break

        if name in products:

            quantity = int(input("Enter quantity: "))

            if quantity <
            = 0:
                print("Enter a valid quantity!")

            elif quantity > products[name]["stock"]:
                print("Insufficient stock!")

            else:

                price = products[name]["price"]

                amount = price * quantity

                total = total + amount

                products[name]["stock"] -= quantity

                print("Product:", name)
                print("Amount:", amount)

        else:
            print("Product not found!")

    # Apply discount

    if total > 300:
        discount = total * 10 / 100

    else:
        discount = 0

    final_amount = total - discount

    print("\n----- FINAL BILL -----")
    print("Total:", total)
    print("Discount:", discount)
    print("Final Amount:", final_amount)


# 7. MAIN MENU

def main():

    while True:

        print("\n==============================")
        print(" MOM'S TWIN BLISS")
        print(" INVENTORY & BILLING SYSTEM")
        print("==============================")

        print("1. Display Products")
        print("2. Add Product")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Calculate Bill")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_products()

        elif choice == "2":
            add_product()

        elif choice == "3":
            update_product()

        elif choice == "4":
            delete_product()

        elif choice == "5":
            calculate_bill()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice! Try again.")


# START PROGRAM

main()
