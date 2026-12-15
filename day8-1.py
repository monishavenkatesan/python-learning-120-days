
def calculate_total(price1, price2, quantity1, quantity2):
    return (price1 * quantity1) + (price2 * quantity2)


def calculate_bill(price1, price2, quantity1, quantity2, discount_percentage):
    total = calculate_total(price1, price2, quantity1, quantity2)

    discount = total * discount_percentage / 100

    final_amount = total - discount

    return final_amount


final_amount = calculate_bill(120, 110, 2, 2, 15)

print("Final Amount:", final_amount)
