# 13. Program to find maximum of two numbers

A = float(input("Enter first number: "))
B = float(input("Enter second number: "))

if A > B:
    print("The maximum number is:", A)
elif B > A:
    print("The maximum number is:", B)
else:
    print("Both numbers are equal.")
