# Calculate the present value (P) needed to achieve a future value (F) in a savings account

# Prompt the user to input the annual interest rate
# Example: If the interest rate is 5%, the user should input 0.05
r = float(input("Enter the annual interest rate (r) as a decimal: ")) #annual interest rate

# Known variables:
F = 10000  # The desired future value, which is $10,000
n = 10     # The number of years, which is 10, the money will be left in the account to grow

# Formula to calculate the present value (P)
# This formula calculates how much money needs to be deposited today (P) to reach the desired future value (F)
# after 'n' years, given a certain annual interest rate (r).
# The formula used is P = F / (1 + r)^n, where:
# P = Present Value (the amount to deposit today)
# F = Future Value (the desired amount in the account after 'n' years, $10,000)
# r = Annual interest rate (expressed as a decimal)
# n = Number of years the money is invested or left to grow
# 1 + r is a growth factor that accounts for both the original ammount and interest earned
# # **= Exponent
P = F / ((1 + r) ** n)

# Output the calculated present value
# The value is rounded to 2 decimal places to represent it in dollars and cents format
# P = Value 
# 2 = The number of decimal places needed (.00)
# f = Fixed number of digits after the decimal place
print(f"To achieve a future value of ${F}, you will need to deposit: ${round(P, 2)}")