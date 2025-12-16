class Customer:
    pass

c1 = Customer()

class Customer:
    def __init__(self, name):
        self.name = name

c1 = Customer("Claus")
c2 = Customer("Anna")

class Account:
    bank_name = "Nordea"   # class attribute

    def __init__(self, account_number):
        self.account_number = account_number  # instance attribute


class Account:
    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        self._balance += amount

    def get_balance(self):
        return self._balance

class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

class Customer:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Customer(name={self.name})"
    
class Person:
    def __init__(self, name):
        self.name = name

class Customer(Person):
    def __init__(self, name, customer_id):
        super().__init__(name)
        self.customer_id = customer_id


class Account:
    def get_type(self):
        return "Generic account"

class SavingsAccount(Account):
    def get_type(self):
        return "Savings account"
    
class Account:
    def __init__(self, account_number):
        self.account_number = account_number

    def __str__(self):
        return f"Account #{self.account_number}"

class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)
    
    