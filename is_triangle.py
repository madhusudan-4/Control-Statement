'''12. You are given 3 integer angles(in degrees), A, B, and C, of a triangle. 
You have to tell  whether the triangle is valid or not. 
A triangle is valid if the sum of its angles equals 180. '''

A = int(input("Enter first angle: "))
B = int(input("Enter second angle: "))
C = int(input("Enter third angle: "))

if A > 0 and B > 0 and C > 0 and (A + B + C == 180):
    print("Yes, the triangle is valid.")
else:
    print("No, the triangle is not valid.")
