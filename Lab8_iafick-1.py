"""
Program Name: UPC Validator
Author: Imran Afick
Purpose: Validate a 12-digit UPC-A code using the check digit algorithm
Starter Code: None
Date: 06/24/2026
"""

def find_UPC(first11):
    odd_sum = 0
    even_sum = 0

    for i in range(len(first11)):
        digit = int(first11[i])

        if i % 2 == 0:
            odd_sum += digit
        else:
            even_sum += digit

    total = (odd_sum * 3) + even_sum
    return (10 - (total % 10)) % 10

upc = input("Enter a 12-digit UPC: ")

while len(upc) != 12 or not upc.isdigit():
    print("Error: UPC must be exactly 12 digits.") # improved output formatting
    upc = input("Enter a 12-digit UPC: ")

first11 = upc[:11]
actual_digit = int(upc[11])

print()
print(f"The first 11 digits are '{first11}'.")
print(f"The provided check digit is '{actual_digit}'.")
print()
print("Calculating...")
print()

expected_digit = find_UPC(first11)

print(f"The expected check digit is {expected_digit}.")
print()
if expected_digit == actual_digit:
    print("This is a VALID UPC.")
else:
    print("This is an INVALID UPC.")