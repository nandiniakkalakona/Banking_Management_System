
import re


# Validate Customer ID
def validate_customer_id(customer_id):

    pattern = r"^C\d{3}$"

    if re.match(pattern, customer_id):
        return True

    return False


# Validate Email
def validate_email(email):

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    if re.match(pattern, email):
        return True

    return False


# Validate Mobile Number
def validate_mobile(mobile):

    pattern = r"^[6-9]\d{9}$"

    if re.match(pattern, mobile):
        return True

    return False


# Validate Account Number
def validate_account_number(account_number):

    pattern = r"^ACC\d{4}$"

    if re.match(pattern, account_number):
        return True

    return False
