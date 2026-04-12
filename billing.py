def calculate_bill(consultation, medicine):
    if consultation < 0 or medicine < 0:
        raise ValueError("Amounts must be positive")

    total = consultation + medicine

    if total > 5000:
        total *= 0.9
        print("Discount Applied (10%)")

    return total
