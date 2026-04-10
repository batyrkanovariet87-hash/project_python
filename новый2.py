def order_total(items, delivery=True,
                discount_code=None):
    total = sum(items.values())
    if delivery:
        total += 200
    if discount_code == "SALE10":
        total *= 0.9

    print("жалпы сумма", total)
order_total(items={"pizza": 500, "cola": 100}, delivery=True)

order_total(items={"pizza": 500, "cola": 100}, delivery=False, discount_code="SALE10")

order_total(delivery=True, discount_code="SALE10", items={"burger": 300, "cola": 100})