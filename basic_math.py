# Basic Mathematical Operations in Python

# 1. Addition
a = 10
b = 5
addition = a + b
print(f"Addition: {a} + {b} = {addition}")

# 2. Subtraction
subtraction = a - b
print(f"Subtraction: {a} - {b} = {subtraction}")

# 3. Multiplication
multiplication = a * b
print(f"Multiplication: {a} * {b} = {multiplication}")

# 4. Division
division = a / b
print(f"Division: {a} / {b} = {division}")

# 5. Floor Division (returns integer result)
floor_division = a // b
print(f"Floor Division: {a} // {b} = {floor_division}")

# 6. Modulus (returns remainder)
modulus = a % b
print(f"Modulus: {a} % {b} = {modulus}")

# 7. Exponentiation (power)
exponentiation = a ** b
print(f"Exponentiation: {a} ** {b} = {exponentiation}")

# Using the math module for more operations
import math

# 8. Square root
number = 16
square_root = math.sqrt(number)
print(f"Square root of {number}: {square_root}")

# 9. Factorial
number = 5
factorial = math.factorial(number)
print(f"Factorial of {number}: {factorial}")

# 10. Absolute value
negative_number = -25
absolute_value = abs(negative_number)
print(f"Absolute value of {negative_number}: {absolute_value}")

# 11. Power using math module
base = 2
exponent = 8
power = math.pow(base, exponent)
print(f"Power: {base} to the power of {exponent} = {power}")

# 12. Rounding
pi_value = math.pi
rounded = round(pi_value, 2)
print(f"Pi rounded to 2 decimals: {rounded}")

# Creating a simple calculator function
def calculator(x, y, operation):
    """Simple calculator function"""
    if operation == '+':
        return x + y
    elif operation == '-':
        return x - y
    elif operation == '*':
        return x * y
    elif operation == '/':
        return x / y if y != 0 else "Cannot divide by zero"
    elif operation == '**':
        return x ** y
    else:
        return "Invalid operation"

# Using the calculator function
print(f"\nUsing calculator function:")
print(f"15 + 3 = {calculator(15, 3, '+')}")
print(f"15 - 3 = {calculator(15, 3, '-')}")
print(f"15 * 3 = {calculator(15, 3, '*')}")
print(f"15 / 3 = {calculator(15, 3, '/')}")
print(f"15 ** 3 = {calculator(15, 3, '**')}")