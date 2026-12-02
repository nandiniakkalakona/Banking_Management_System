
from storage import load_data, save_data
from validation import validate_account_number, validate_customer_id


# Function to create a bank account
def create_account():

    print("\n----- CREATE BANK ACCOUNT -----")

    accounts = load_data("accounts.json")
    customers = load_data("customers.json")

    account_number = input("Enter Account Number: ")

    if not validate_account_number(account_number):
        print("Invalid Account Number! Example: ACC1001")
        return

    for account in accounts:
        if account["account_number"] == account_number:
            print("Account Number already exists!")
            return

    customer_id = input("Enter Customer ID: ")

    if not validate_customer_id(customer_id):
        print("Invalid Customer ID! Example: C101")
        return

    customer_exists = False

    for customer in customers:
        if customer["customer_id"] == customer_id:
            customer_exists = True
            break

    if not customer_exists:
        print("Customer does not exist!")
        return

    account_type = input("Enter Account Type (Savings/Current): ").strip().capitalize()

    if account_type not in ["Savings", "Current"]:
        print("Invalid Account Type! Choose Savings or Current.")
        return

    try:
        balance = float(input("Enter Opening Balance: "))
    except ValueError:
        print("Please enter a valid amount!")
        return

    if balance < 0:
        print("Opening balance cannot be negative!")
        return

    account = {
        "account_number": account_number,
        "customer_id": customer_id,
        "account_type": account_type,
        "balance": balance,
        "status": "Active"
    }

    accounts.append(account)

    save_data("accounts.json", accounts)

    print("\nBank Account Created Successfully!")


# Function to view all accounts
def view_accounts():

    print("\n----- ALL BANK ACCOUNTS -----")

    accounts = load_data("accounts.json")

    if len(accounts) == 0:
        print("No accounts found!")

    else:
        for account in accounts:

            print("----------------------------")
            print("Account Number:", account["account_number"])
            print("Customer ID:", account["customer_id"])
            print("Account Type:", account["account_type"])
            print("Balance:", account["balance"])
            print("Status:", account["status"])


# Function to search an account
def search_account():

    print("\n----- SEARCH ACCOUNT -----")

    accounts = load_data("accounts.json")

    account_number = input("Enter Account Number to search: ")

    for account in accounts:

        if account["account_number"] == account_number:

            print("\nAccount Found!")
            print("----------------------------")
            print("Account Number:", account["account_number"])
            print("Customer ID:", account["customer_id"])
            print("Account Type:", account["account_type"])
            print("Balance:", account["balance"])
            print("Status:", account["status"])

            return

    print("Account Not Found!")


# Function to close a bank account
def close_account():

    print("\n----- CLOSE BANK ACCOUNT -----")

    accounts = load_data("accounts.json")

    account_number = input("Enter Account Number to close: ")

    for account in accounts:

        if account["account_number"] == account_number:

            print("\nAccount Found!")
            print("Account Number:", account["account_number"])
            print("Customer ID:", account["customer_id"])
            print("Balance:", account["balance"])
            print("Status:", account["status"])

            if account["status"] == "Closed":
                print("Account is already closed!")
                return

            # Check account balance
            if account["balance"] > 0:
                print("\nCannot close this account!")
                print("Please withdraw the remaining balance first.")
                return

            confirm = input(
                "Are you sure you want to close this account? (yes/no): "
            )

            if confirm.lower() == "yes":

                account["status"] = "Closed"

                save_data("accounts.json", accounts)

                print("Account Closed Successfully!")

            else:
                print("Account Closure Cancelled!")

            return

    print("Account Not Found!")
