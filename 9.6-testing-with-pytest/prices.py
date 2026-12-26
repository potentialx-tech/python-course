def final_price(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("The discount goes from 0 to 100")
    total = price * (1 - percent / 100)
    return round(total, 2)
