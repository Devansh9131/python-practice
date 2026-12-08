class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
        else:
            self.balance += amount
            print(f"Deposit: {amount}, Balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Withdraw: {amount}, Balance: {self.balance}")

    def account_details(self):
        print(f"Owner: {self.owner}, Balance: {self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=5):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance / 100 * self.interest_rate
        self.balance += interest
        print(f"Interest added: {interest}. Balance: {self.balance}")


account1 = SavingsAccount("John")
account1.account_details()
account1.deposit(500)
account1.account_details()
account1.withdraw(300)
account1.withdraw(300)
account1.deposit(0)
account1.deposit(-50)
account1.withdraw(0)
account1.withdraw(-50)
account1.account_details()
account1.add_interest()
account1.withdraw(300)
account2 = SavingsAccount('Jojo',1000,10)
account2.account_details()
account2.add_interest()
