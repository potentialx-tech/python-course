from contextlib import contextmanager


# The same context manager, built with a generator
@contextmanager
def transaction(balances):
    backup = dict(balances)
    try:
        yield balances
    except ValueError as error:
        balances.clear()
        balances.update(backup)
        print(f"Everything was undone: {error}")


balances = {"amy": 500, "ben": 100}

with transaction(balances) as b:
    b["amy"] -= 900
    b["ben"] += 900
    if b["amy"] < 0:
        raise ValueError("insufficient funds")
print(balances)
