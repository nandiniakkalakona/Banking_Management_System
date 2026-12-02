
from customer.customer import customer_menu
from account.account import create_account, view_accounts, search_account, close_account
from transaction.transaction import deposit, withdraw, check_balance, transaction_history, search_transaction
from reports.reports import banking_reports


while True:

    print("\n" + "=" * 45)
    print("       BANKING MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Customer Management")
    print("2. Account Management")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Reports")
    print("8. Search Transaction")
    print("9. Exit")

    try:
        choice = input("\nEnter your choice: ").strip()

    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Thank you!")
        break

    if choice == "1":

        customer_menu()

    elif choice == "2":

        while True:

            print("\n===== ACCOUNT MANAGEMENT =====")
            print("1. Create Account")
            print("2. View All Accounts")
            print("3. Search Account")
            print("4. Close Account")
            print("5. Back to Main Menu")

            try:
                account_choice = input("Enter your choice: ").strip()

            except (EOFError, KeyboardInterrupt):
                print("\nReturning to main menu...")
                break

            if account_choice == "1":
                create_account()

            elif account_choice == "2":
                view_accounts()

            elif account_choice == "3":
                search_account()

            elif account_choice == "4":
                close_account()

            elif account_choice == "5":
                break

            else:
                print("Invalid Choice! Please try again.")

    elif choice == "3":

        deposit()

    elif choice == "4":

        withdraw()

    elif choice == "5":

        check_balance()

    elif choice == "6":

        transaction_history()

    elif choice == "7":

        banking_reports()

    elif choice == "8":

        search_transaction()

    elif choice == "9":

        print("\nThank you for using Banking Management System!")
        break

    else:

        print("Invalid choice! Please enter a number between 1 and 9.")
