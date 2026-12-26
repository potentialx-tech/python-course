class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited {amount}. Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"{self.owner}: insufficient funds")
        else:
            self.balance -= amount
            print(f"{self.owner} withdrew {amount}. Balance: {self.balance}")


anna_account = Account("Anna", 100)
leo_account = Account("Leo")
print(anna_account.owner, anna_account.balance)
print(leo_account.owner, leo_account.balance)
anna_account.deposit(30)
leo_account.withdraw(20)
leo_account.deposit(50)
leo_account.withdraw(20)
