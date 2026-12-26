# A context manager built with a class
class Transaction:
    def __init__(self, balances):
        self.balances = balances

    def __enter__(self):
        self.backup = dict(self.balances)
        return self.balances

    def __exit__(self, kind, error, trace):
        if error is not None:
            self.balances.clear()
            self.balances.update(self.backup)
            print(f"Everything was undone: {error}")
        return True


balances = {"amy": 500, "ben": 100}

with Transaction(balances) as b:
    b["amy"] -= 300
    b["ben"] += 300
print(balances)

with Transaction(balances) as b:
    b["amy"] -= 900
    b["ben"] += 900
    if b["amy"] < 0:
        raise ValueError("insufficient funds")
print(balances)
