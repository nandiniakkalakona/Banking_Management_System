
from storage import load_data, save_data
from validation import validate_customer_id, validate_email, validate_mobile


# Function to create a customer
def create_customer():

    print("\n----- CREATE CUSTOMER -----")

    customers = load_data("customers.json")

    customer_id = input("Enter Customer ID: ")

    # Validate Customer ID
    if not validate_customer_id(customer_id):
        print("Invalid Customer ID! Example: C101")
        return

    # Check duplicate Customer ID
    for customer in customers:
        if customer["customer_id"] == customer_id:
            print("Customer ID already exists!")
            return

    name = input("Enter Customer Name: ")

    email = input("Enter Email: ")

    # Validate Email
    if not validate_email(email):
        print("Invalid Email Address!")
        return

    mobile = input("Enter Mobile Number: ")

    # Validate Mobile
    if not validate_mobile(mobile):
        print("Invalid Mobile Number! Enter a 10-digit number.")
        return

    customer = {
        "customer_id": customer_id,
        "name": name,
        "email": email,
        "mobile": mobile
    }

    customers.append(customer)

    save_data("customers.json", customers)

    print("\nCustomer Created Successfully!")


# Function to view all customers
def view_customers():

    print("\n----- CUSTOMER DETAILS -----")

    customers = load_data("customers.json")

    if len(customers) == 0:
        print("No customers found!")

    else:
        for customer in customers:

            print("----------------------------")
            print("Customer ID:", customer["customer_id"])
            print("Name:", customer["name"])
            print("Email:", customer["email"])
            print("Mobile:", customer["mobile"])


# Function to search a customer
def search_customer():

    print("\n----- SEARCH CUSTOMER -----")

    customers = load_data("customers.json")

    customer_id = input("Enter Customer ID to search: ")

    for customer in customers:

        if customer["customer_id"] == customer_id:

            print("\nCustomer Found!")
            print("----------------------------")
            print("Customer ID:", customer["customer_id"])
            print("Name:", customer["name"])
            print("Email:", customer["email"])
            print("Mobile:", customer["mobile"])

            return

    print("Customer Not Found!")


# Function to update customer details
def update_customer():

    print("\n----- UPDATE CUSTOMER -----")

    customers = load_data("customers.json")

    customer_id = input("Enter Customer ID to update: ")

    for customer in customers:

        if customer["customer_id"] == customer_id:

            print("\nCustomer Found!")

            print("Current Name:", customer["name"])
            print("Current Email:", customer["email"])
            print("Current Mobile:", customer["mobile"])

            name = input("Enter New Name: ")

            email = input("Enter New Email: ")

            # Validate Email
            if not validate_email(email):
                print("Invalid Email Address!")
                return

            mobile = input("Enter New Mobile: ")

            # Validate Mobile
            if not validate_mobile(mobile):
                print("Invalid Mobile Number! Enter a 10-digit number.")
                return

            # Update customer details
            customer["name"] = name
            customer["email"] = email
            customer["mobile"] = mobile

            save_data("customers.json", customers)

            print("\nCustomer Updated Successfully!")

            return

    print("Customer Not Found!")


# Function to delete a customer
def delete_customer():

    print("\n----- DELETE CUSTOMER -----")

    customers = load_data("customers.json")
    accounts = load_data("accounts.json")

    customer_id = input("Enter Customer ID to delete: ")

    # Find customer
    for customer in customers:

        if customer["customer_id"] == customer_id:

            print("\nCustomer Found!")
            print("Name:", customer["name"])
            print("Email:", customer["email"])
            print("Mobile:", customer["mobile"])

            # Check whether customer has an account
            for account in accounts:

                if account["customer_id"] == customer_id:

                    print("\nCannot delete this customer!")
                    print("This customer has a bank account.")
                    return

            confirm = input(
                "Are you sure you want to delete? (yes/no): "
            )

            if confirm.lower() == "yes":

                customers.remove(customer)

                save_data("customers.json", customers)

                print("Customer Deleted Successfully!")

            else:
                print("Deletion Cancelled!")

            return

    print("Customer Not Found!")


# Customer Management Menu
def customer_menu():

    while True:

        print("\n===== CUSTOMER MANAGEMENT =====")

        print("1. Create Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_customer()

        elif choice == "2":
            view_customers()

        elif choice == "3":
            search_customer()

        elif choice == "4":
            update_customer()

        elif choice == "5":
            delete_customer()

        elif choice == "6":
            break

        else:
            print("Invalid Choice! Please try again.")
