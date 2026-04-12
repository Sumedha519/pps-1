def validate_age(age):
    if age <= 0:
        raise ValueError("Invalid age")

def validate_amount(amount):
    if amount < 0:
        raise ValueError("Invalid amount")
