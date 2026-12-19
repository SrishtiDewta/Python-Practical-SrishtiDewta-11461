# Program: Bank Account Management System

class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):

        # Static method validation
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid Account Number!")

        # Protected variable
        self._account_number = account_number

        # Public variable
        self.name = name

        # Private variable
        self.__balance = balance

        # Transaction History
        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account created with balance Rs. {balance}"
        )

    # Deposit Function
    def deposit(self, amount):

        if amount <= 0:
            print("Deposit amount must be positive.")
            return

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited Rs. {amount}"
        )

        print("Amount deposited successfully!")
        print("Current Balance:", self.__balance)

    # Withdraw Function
    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive.")

        elif amount > self.__balance:
            print("Insufficient Balance! Overdraft not allowed.")

        else:
            self.__balance -= amount

            self.transaction_history.append(
                f"Withdrawn Rs. {amount}"
            )

            print("Withdrawal successful!")
            print("Current Balance:", self.__balance)

    # Transfer Function
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Transfer amount must be positive.")

        elif amount > self.__balance:
            print("Insufficient Balance!")

        else:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                f"Transferred Rs. {amount} to {receiver._account_number}"
            )

            receiver.transaction_history.append(
                f"Received Rs. {amount} from {self._account_number}"
            )

            print("Transfer successful!")

    # Display Account Details
    def display_details(self):

        print("\n------ ACCOUNT DETAILS ------")
        print("Account Number:", self._account_number)
        print("Account Holder:", self.name)
        print("Balance: Rs.", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    # Display Transaction History
    def show_history(self):

        print("\n------ TRANSACTION HISTORY ------")

        if len(self.transaction_history) == 0:
            print("No transactions found.")
        else:
            for transaction in self.transaction_history:
                print(transaction)

    # Class Method to Update Interest Rate
    @classmethod
    def update_interest_rate(cls, new_rate):

        if new_rate < 0:
            print("Interest rate cannot be negative.")
        else:
            cls.interest_rate = new_rate
            print("Interest rate updated successfully!")

    # Static Method to Validate Account Number
    @staticmethod
    def validate_account_number(account_number):

        return account_number.isdigit() and len(account_number) == 10


# Dictionary to manage multiple accounts
accounts = {}


# Main Menu
while True:

    print("\n========== BANK MANAGEMENT SYSTEM ==========")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Display Account Details")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        account_number = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(account_number):
            print("Invalid account number!")
            continue

        if account_number in accounts:
            print("Account already exists!")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Opening balance cannot be negative.")
                continue

            account = BankAccount(account_number, name, balance)

            accounts[account_number] = account

            print("Account created successfully!")

        except ValueError:
            print("Please enter a valid balance.")

    elif choice == "2":

        number = input("Enter account number: ")

        if number in accounts:

            try:
                amount = float(input("Enter deposit amount: "))
                accounts[number].deposit(amount)

            except ValueError:
                print("Invalid amount!")

        else:
            print("Account not found!")

    elif choice == "3":

        number = input("Enter account number: ")

        if number in accounts:

            try:
                amount = float(input("Enter withdrawal amount: "))
                accounts[number].withdraw(amount)

            except ValueError:
                print("Invalid amount!")

        else:
            print("Account not found!")

    elif choice == "4":

        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:

            if sender == receiver:
                print("Cannot transfer to the same account.")

            else:
                try:
                    amount = float(input("Enter transfer amount: "))

                    accounts[sender].transfer(
                        accounts[receiver], amount
                    )

                except ValueError:
                    print("Invalid amount!")

        else:
            print("Sender or receiver account not found!")

    elif choice == "5":

        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].display_details()
        else:
            print("Account not found!")

    elif choice == "6":

        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].show_history()
        else:
            print("Account not found!")

    elif choice == "7":

        try:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest_rate(rate)

        except ValueError:
            print("Enter a valid interest rate!")

    elif choice == "8":

        print("Total Accounts Created:", BankAccount.total_accounts)

    elif choice == "9":

        print("Thank you for using Bank Management System!")
        break

    else:

        print("Invalid choice! Please try again.")