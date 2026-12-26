class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"{self.owner}: insufficient funds")
        else:
            self.balance -= amount

    def describe(self):
        return f"{self.owner}'s account: {self.balance}"


class SavingsAccount(Account):
    def __init__(self, owner, balance=0, rate=5):
        super().__init__(owner, balance)
        self.rate = rate

    def apply_interest(self):
        self.balance += self.balance * self.rate // 100

    def describe(self):
        return f"{super().describe()} (savings at {self.rate}%)"


savings = SavingsAccount("Leo", 1000)
savings.deposit(200)
savings.apply_interest()
print(savings.describe())

regular = Account("Anna", 500)
print(regular.describe())
print(isinstance(savings, Account), isinstance(regular, SavingsAccount))
