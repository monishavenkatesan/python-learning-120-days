
def calculate_total(price, quantity):
    return price * quantity


def calculate_bill(price, quantity, discount_percentage):
    total = calculate_total(price, quantity)

    discount = total * discount_percentage / 100

    final_amount = total - discount

    return final_amount


final_amount = calculate_bill(120, 3, 10)

print("Final Amount:", final_amount)
