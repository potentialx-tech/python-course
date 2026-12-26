class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @property
    def owner(self):
        return self._owner

    @owner.setter
    def owner(self, new):
        if new.strip() == "":
            raise ValueError("The owner can't be empty")
        self._owner = new

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount


account = Account("Anna", 100)
account.withdraw(30)
print(account.balance)
account.owner = "Anna Lopez"
print(account.owner)
try:
    account.owner = ""
except ValueError as error:
    print("Error:", error)
