'''
Simple Banking System (User Input Version)
Features:
1. Create account
2. Deposit money
3. Withdraw money
4. Check balance
5. Exit
'''
class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New Balance = {self.balance}")
        else:
            print("Deposit amount must be positive!")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New Balance = {self.balance}")
        else:
            print("Insufficient balance or invalid amount!")

    def check_balance(self):
        print(f"Account: {self.account_number}, Name: {self.name}, Balance: {self.balance}")

accounts = {}

while True:
    print("\n----- Banking System -----")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            acc_no = int(input("Enter Account Number: "))
            name = input("Enter Name: ")
            if acc_no not in accounts:
                accounts[acc_no] = BankAccount(acc_no, name)
                print("Account created successfully!")
            else:
                print("Account already exists!")
        except Exception:
            print("Invaid details")

    elif choice == "2":
        try:
            acc_no = int(input("Enter Account Number: "))
            if acc_no in accounts:
                amount = float(input("Enter deposit amount: "))
                accounts[acc_no].deposit(amount)
            else:
                print("Account not found!")
        except Exception:
            print("Invalid details")

    elif choice == "3":
        try:
            acc_no = int(input("Enter Account Number: "))
            if acc_no in accounts:
                amount = float(input("Enter withdrawal amount: "))
                accounts[acc_no].withdraw(amount)
            else:
                print("Account not found!")
        except Exception:
            print("Invalid details")

    elif choice == "4":
        try:
            acc_no = int(input("Enter Account Number: "))
            if acc_no in accounts:
                accounts[acc_no].check_balance()
            else:
                print("Account not found!")
        except Exception:
            print("Invalid details")

    elif choice == "5":
        print("Exiting Banking System. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
