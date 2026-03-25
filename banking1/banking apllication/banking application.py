class BankAccount:
    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited successfully.")
        print(f"New Balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient Balance!")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
            print(f"Remaining Balance: ₹{self.balance}")

    def check_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")
        print(f"Current Balance: ₹{self.balance}")



account1 = BankAccount("prasanthi", "1234567890", 10000)

account1.check_balance()
account1.deposit(500)
account1.withdraw(300)
account1.check_balance()