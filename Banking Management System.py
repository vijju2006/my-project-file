class Account:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited Successfully.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful.")
        else:
            print("Insufficient Balance.")

    def display(self):
        print("\nAccount Number:", self.acc_no)
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


class Bank:
    def __init__(self):
        self.accounts = []

    def create_account(self):
        acc_no = input("Enter Account Number: ")
        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Balance: "))
        self.accounts.append(Account(acc_no, name, balance))
        print("Account Created Successfully.")

    def search_account(self):
        acc_no = input("Enter Account Number: ")
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                acc.display()
                return acc
        print("Account Not Found.")
        return None

    def deposit_amount(self):
        acc = self.search_account()
        if acc:
            amount = float(input("Enter Deposit Amount: "))
            acc.deposit(amount)

    def withdraw_amount(self):
        acc = self.search_account()
        if acc:
            amount = float(input("Enter Withdraw Amount: "))
            acc.withdraw(amount)

    def display(self):
        if len(self.accounts) == 0:
            print("No Accounts Available.")
        else:
            for acc in self.accounts:
                acc.display()


bank = Bank()

while True:
    print("\n---------BANK ACCOUNT MANAGEMENT SYSTEM -----------")
    print("1. Create Account")
    print("2. Search Account")
    print("3. Deposit Amount")
    print("4. Withdraw Amount")
    print("5. Display All Accounts")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        bank.create_account()
    elif choice == "2":
        bank.search_account()
    elif choice == "3":
        bank.deposit_amount()
    elif choice == "4":
        bank.withdraw_amount()
    elif choice == "5":
        bank.display()
    elif choice == "6":
        print("Exit")
        break
    else:
        print("Invalid Choice.")