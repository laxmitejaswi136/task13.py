# ==================================================
# Program: Arithmetic Operations Using Two Numbers
# Description:
# This program takes two numbers from the user and
# performs Addition, Subtraction, Multiplication,
# and Division. It also handles division by zero.
# ==================================================

# Taking input from the user
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

# Performing arithmetic operations
addition_result = first_number + second_number
subtraction_result = first_number - second_number
multiplication_result = first_number * second_number

# Displaying results
print("\n===== Arithmetic Operation Results =====")
print("Addition       :", addition_result)
print("Subtraction    :", subtraction_result)
print("Multiplication :", multiplication_result)

# Handling division by zero
if second_number != 0:
    division_result = first_number / second_number
    print("Division       :", division_result)
else:
    print("Division       : Error! Cannot divide by zero.")

print("========================================")