#7. Read three angles of triangles and determine their types(Right triangle, Obtuse triangle, Acute triangle). 
angle_1=int(input("Enter the first angle : "))
angle_2=int(input("Enter the second angle : "))
angle_3=int(input("Enter the third angle : "))
if (angle_1+angle_2+angle_3==180):
    if (angle_1==90 or angle_2==90 or angle_3==90):
        print("Right triangle")
    elif(angle_1<90 and angle_2<90 and angle_3<90):
        print("Acute triangle")
    else:
        print("Obtuse triangle")
else:
    print("Not a triangle")
