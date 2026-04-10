# Берилген маалымат
products = [
    {"id": 1, "name": "Phone", "price": 20000, "stock": 5},
    {"id": 2, "name": "Laptop", "price": 50000, "stock": 3},
    {"id": 3, "name": "Headphones", "price": 3000, "stock": 10}
]

cart = []


def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None


#  Себетке продукт кошуу
def add_to_cart(product_id, quantity):
    product = find_product(product_id)

    # Продукт жок болсо
    if product is None:
        return False

    # Stock жетишсиз болсо
    if product["stock"] < quantity:
        return False

    # Cart ичинде барбы текшерүү

    for item in cart:
        if item["id"] == product_id:
            item["quantity"] += quantity
            product["stock"] -= quantity
            return True

    # Эгер cart ичинде жок болсо
    cart.append({
        "id": product["id"],
        "name": product["name"],
        "price": product["price"],
        "quantity": quantity
    })

    product["stock"] -= quantity
    return True



def calculate_total():
    total = 0
    for item in cart:
        total += item["price"] * item["quantity"]
    return total


def apply_discount(total):
    if total >= 100000:
        return total * 0.8   # 20% скидка
    elif total >= 50000:
        return total * 0.9   # 10% скидка
    else:
        return total



def checkout():
    total = calculate_total()
    final_total = apply_discount(total)
    return final_total


# Негизги программа

add_to_cart(1, 2)   # 2 Phone
add_to_cart(2, 1)   # 1 Laptop
add_to_cart(3, 3)   # 3 Headphones

final_price = checkout()

print("Акыркы сумма:", final_price)