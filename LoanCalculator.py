# Amira Batekh
# ISCI 1117

# function to calculate monthly payment

def loan_payment(amount, rate, months):

    rate = rate / 100

    if rate == 0:
        payment = amount / months

    else:
        payment = (rate * amount) / (1 - (1 + rate) ** (-months))

    return payment


# ask user for loan information

amount = float(input("Enter the loan amount: "))
rate = float(input("Enter the monthly interest rate (%): "))
months = int(input("Enter the number of months: "))


# monthly payment

if months > 0:
    payment = loan_payment(amount, rate, months)

    # result
    print(f"Monthly payment: ${payment:.2f}")

else:
    print("Error: Number of months must be greater than 0.")
