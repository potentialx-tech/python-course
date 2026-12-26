# Inventory for a stationery store


class OutOfStockError(Exception):
    pass


inventory = {"notebooks": 5, "pencils": 12}


def sell(product, amount):
    if amount <= 0:
        raise ValueError(f"Amount {amount}: must be greater than 0.")
    stock = inventory[product]
    if amount > stock:
        raise OutOfStockError(f"Only {stock} left; asked for {amount}.")
    inventory[product] -= amount


orders = [("notebooks", 2), ("pencils", -1), ("notebooks", 8)]
for product, amount in orders:
    try:
        sell(product, amount)
        print(f"Sold {amount} {product}.")
    except OutOfStockError as error:
        print("Out of stock:", error)
    except ValueError as error:
        print("Invalid order:", error)
print(inventory)
