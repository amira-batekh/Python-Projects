# Amira Batekh
# ISCI 1117
# Division Calculator

# Request two numbers
try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Divide the first number by the second
    result = num1 / num2
    print("Result:", result)

# Handle division by zero
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

# Handle invalid input
except ValueError:
    print("Error: Please enter valid numbers.")

# Display completion message
finally:
    print("Program completed.")
