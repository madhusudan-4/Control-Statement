# 14. Write a program to input three numbers(A, B & C) from the user and print the minimum element among A, B & C. 

A = float(input("Enter first number: "))
B = float(input("Enter second number: "))
C = float(input("Enter third number: "))

if A <= B and A <= C:
    print("The minimum number is:", A)
elif B <= A and B <= C:
    print("The minimum number is:", B)
else:
    print("The minimum number is:", C)
