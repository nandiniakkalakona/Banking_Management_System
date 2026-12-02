
from storage import load_data, save_data
from datetime import datetime


# Function to generate a unique transaction ID
def generate_transaction_id(transactions):

    max_id = 0

    for transaction in transactions:

        transaction_id = transaction["transaction_id"]

        if transaction_id.startswith("T"):
            try:
                number = int(transaction_id[1:])

                if number > max_id:
                    max_id = number

            except ValueError:
                continue

    return "T" + str(max_id + 1).zfill(3)


# Function to deposit money
def deposit():

    print("\n----- DEPOSIT MONEY -----")

    accounts = load_data("accounts.json")
    transactions = load_data("transactions.json")

    account_number = input("Enter Account Number: ")

    for account in accounts:

        if account["account_number"] == account_number:

            if account["status"] != "Active":
                print("Account is closed! Deposit not allowed.")
                return

            try:
                amount = float(input("Enter Deposit Amount: "))
            except ValueError:
                print("Please enter a valid number!")
                return

            if amount <= 0:
                print("Deposit amount must be positive!")
                return

            account["balance"] += amount

            transaction = {
                "transaction_id": generate_transaction_id(transactions),
                "account_number": account_number,
                "transaction_type": "Deposit",
                "amount": amount,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "balance_after_transaction": account["balance"]
            }

            transactions.append(transaction)

            save_data("accounts.json", accounts)
            save_data("transactions.json", transactions)

            print("\nDeposit Successful!")
            print("Transaction ID:", transaction["transaction_id"])
            print("Deposited Amount:", amount)
            print("New Balance:", account["balance"])

            return

    print("Account Not Found!")


# Function to withdraw money
def withdraw():

    print("\n----- WITHDRAW MONEY -----")

    accounts = load_data("accounts.json")
    transactions = load_data("transactions.json")

    account_number = input("Enter Account Number: ")

    for account in accounts:

        if account["account_number"] == account_number:

            if account["status"] != "Active":
                print("Account is closed! Withdrawal not allowed.")
                return

            try:
                amount = float(input("Enter Withdrawal Amount: "))
            except ValueError:
                print("Please enter a valid number!")
                return

            if amount <= 0:
                print("Withdrawal amount must be positive!")
                return

            if amount > account["balance"]:
                print("Insufficient Balance!")
                return

            account["balance"] -= amount

            transaction = {
                "transaction_id": generate_transaction_id(transactions),
                "account_number": account_number,
                "transaction_type": "Withdraw",
                "amount": amount,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "balance_after_transaction": account["balance"]
            }

            transactions.append(transaction)

            save_data("accounts.json", accounts)
            save_data("transactions.json", transactions)

            print("\nWithdrawal Successful!")
            print("Transaction ID:", transaction["transaction_id"])
            print("Withdrawn Amount:", amount)
            print("Remaining Balance:", account["balance"])

            return

    print("Account Not Found!")


# Function to check account balance
def check_balance():

    print("\n----- CHECK ACCOUNT BALANCE -----")

    accounts = load_data("accounts.json")

    account_number = input("Enter Account Number: ")

    for account in accounts:

        if account["account_number"] == account_number:

            print("\nAccount Found!")
            print("Account Number:", account["account_number"])
            print("Customer ID:", account["customer_id"])
            print("Account Type:", account["account_type"])
            print("Current Balance:", account["balance"])
            print("Account Status:", account["status"])

            return

    print("Account Not Found!")


# Function to view transaction history
def transaction_history():

    print("\n----- TRANSACTION HISTORY -----")

    transactions = load_data("transactions.json")

    account_number = input("Enter Account Number: ")

    found = False

    for transaction in transactions:

        if transaction["account_number"] == account_number:

            print("\nTransaction ID:", transaction["transaction_id"])
            print("Account Number:", transaction["account_number"])
            print("Transaction Type:", transaction["transaction_type"])
            print("Amount:", transaction["amount"])
            print("Date:", transaction["date"])
            print(
                "Balance After Transaction:",
                transaction["balance_after_transaction"]
            )

            print("-" * 35)

            found = True

    if not found:
        print("No Transaction History Found!")


# Function to search transaction by ID
def search_transaction():

    print("\n----- SEARCH TRANSACTION -----")

    transactions = load_data("transactions.json")

    transaction_id = input("Enter Transaction ID: ")

    for transaction in transactions:

        if transaction["transaction_id"] == transaction_id:

            print("\nTransaction Found!")
            print("----------------------------")
            print("Transaction ID:", transaction["transaction_id"])
            print("Account Number:", transaction["account_number"])
            print("Transaction Type:", transaction["transaction_type"])
            print("Amount:", transaction["amount"])
            print("Date:", transaction["date"])
            print(
                "Balance After Transaction:",
                transaction["balance_after_transaction"]
            )

            return

    print("Transaction Not Found!")
