
from storage import load_data


# Function to display banking reports
def banking_reports():

    print("\n========== BANKING REPORTS ==========")

    customers = load_data("customers.json")
    accounts = load_data("accounts.json")
    transactions = load_data("transactions.json")

    # Count customers and accounts
    total_customers = len(customers)
    total_accounts = len(accounts)

    active_accounts = 0
    closed_accounts = 0

    total_deposits = 0
    total_withdrawals = 0
    total_balance = 0

    # Calculate active and closed accounts
    for account in accounts:

        if account["status"] == "Active":
            active_accounts += 1

        elif account["status"] == "Closed":
            closed_accounts += 1

        total_balance += account["balance"]

    # Calculate deposits and withdrawals
    for transaction in transactions:

        if transaction["transaction_type"] == "Deposit":
            total_deposits += transaction["amount"]

        elif transaction["transaction_type"] == "Withdraw":
            total_withdrawals += transaction["amount"]

    # Display reports
    print("\nTotal Customers:", total_customers)
    print("Total Accounts:", total_accounts)
    print("Active Accounts:", active_accounts)
    print("Closed Accounts:", closed_accounts)
    print("Total Deposits:", total_deposits)
    print("Total Withdrawals:", total_withdrawals)
    print("Total Money in Accounts:", total_balance)

    print("=" * 38)
