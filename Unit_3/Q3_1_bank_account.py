# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number  # protected-style attribute
        self.name = name
        self.__balance = balance              # private balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def valid_account(number):
        return number.isdigit() and len(number) >= 4

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit successful.")
        else:
            print("Amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append("Withdrew " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred " + str(amount))
            other.history.append("Received " + str(amount))
            print("Transfer successful.")
        else:
            print("Transfer not possible.")

    def show(self):
        print("Account:", self.account_number, "| Name:", self.name,
              "| Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}

while True:
    print("\n1. Create account  2. Deposit  3. Withdraw")
    print("4. Transfer  5. Show account  6. Update interest  0. Exit")
    choice = input("Choose: ")

    if choice == "1":
        number = input("Account number (at least 4 digits): ")
        if not BankAccount.valid_account(number):
            print("Invalid account number.")
            continue
        if number in accounts:
            print("Account already exists.")
            continue
        name = input("Account holder name: ")
        accounts[number] = BankAccount(number, name)
        print("Account created.")
    elif choice in ["2", "3", "5"]:
        number = input("Account number: ")
        if number not in accounts:
            print("Account not found.")
            continue
        account = accounts[number]
        if choice == "2":
            account.deposit(float(input("Amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Amount: ")))
        else:
            account.show()
    elif choice == "4":
        sender = input("Sender account: ")
        receiver = input("Receiver account: ")
        if sender in accounts and receiver in accounts:
            amount = float(input("Amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account not found.")
    elif choice == "6":
        rate = float(input("New interest rate: "))
        BankAccount.update_interest_rate(rate)
        print("Interest rate updated to", BankAccount.interest_rate, "%")
    elif choice == "0":
        break
    else:
        print("Invalid choice.")

print("Total accounts created:", BankAccount.total_accounts)
