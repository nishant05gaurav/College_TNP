# Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.

def TriangleType (side1, side2, side3):
    if( side1 == side2 == side3):
        print("It's an Equilateral Triangle")
    elif(side1 == side2 or side2 == side3 or side3 == side1):
        print("It's an Isosceles Triangle")
    else:
        print("It's a scalene Triangle")
        
print("Let's check the type of triangle")
side1 = int(input("Enter the first side of the triangle"))
side2 = int(input("Enter the second side of the triangle"))
side3 = int(input("Enter the third side of the triangle"))

TriangleType(side1, side2, side3)