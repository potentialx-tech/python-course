# You already use objects without knowing it
name = "Anna"
print(type(name))
print(name.upper())


class Account:
    pass


anna_account = Account()
anna_account.owner = "Anna"
anna_account.balance = 100

leo_account = Account()
leo_account.owner = "Leo"
leo_account.balance = 50

anna_account.balance = anna_account.balance + 30
print(anna_account.owner, anna_account.balance)
print(leo_account.owner, leo_account.balance)
print(type(anna_account))
print(anna_account is leo_account)
