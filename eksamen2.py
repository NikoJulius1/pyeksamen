class Bank:
    def __init__(self, name="Nordea"):
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def __len__(self):
        return len(self.accounts)

    def __repr__(self):
        return f'{self.__dict__}'

    def __str__(self):
        return f'Bank({self.name}) with {len(self)} accounts'

    def __getitem__(self, index):
        return self.accounts[index]
    
    def __iter__(self):
        return iter(self.accounts)


class Account:
    bankName = "Nordea" # Class attribute
    def __init__(self, acc, customer, balance=0):
        self.account_number = acc # instance attribute
        self.cust = customer # instance attribute
        self.balance = balance # instance attribute

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def __repr__(self):
        return f'{self.__dict__}'

    def __str__(self):
        return f'Account({self.account_number}) - {self.cust.name} - balance={self.balance}'


class Customer:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f'{self.__dict__}'

    def __str__(self):
        return f'Customer({self.name})'
    
##nedarvning
class SavingsAccount(Account):   # child class af Account
    def __init__(self, acc, customer, balance=0, fee=5):
        # kalder parent __init__ 
        Account.__init__(self, acc, customer, balance)
        self.fee = fee

    def withdraw(self, amount):
        # override: hævning koster et fee
        self.balance -= (amount + self.fee)

    def __str__(self):
        return f'SavingsAccount({self.account_number}) - {self.cust.name} - balance={self.balance} - fee={self.fee}'


# Demo
bank = Bank("Nordea")

claus = Customer("Claus")
a1 = Account(123, claus, 500)

bank.add_account(a1)

print(bank.accounts[0].cust.name) # claus

