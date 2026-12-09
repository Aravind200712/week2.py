import math
print("1.Equilateral Triangle")
print("2.Right angled Triangle")
print("3.Scalen Triangle")
print("4.Isosceles Triangle")
choice = int(input("Enter your choice: "))
if (choice == 1):
    b = float(input("Enter the base of triangle:"))
    h = float(input("Enter the height of triangle:"))
    area = (math.sqrt(3)/4) * (b ** 2)
    print("Area of equilateral triangle: ", area)
if (choice == 2):
    b = float(input("Enter the base of triangle: "))
    h = float(input("Enter the height of triangle: "))
    area = 0.5 * b * h
    print("Area of right angled triangle: ", area)
if (choice == 3):
    a = float(input("Enter the first side of triangle: "))
    b = float(input("Enter the base of triangle: "))
    c = float(input("Enter the third side of triangle: "))
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print("Area of scalene triangle: ", area)
if (choice == 4):
    b = float(input("Enter the equal side of triangle: "))
    h = float(input("Enter the height of triangle: "))
    area = 0.5 * b * h
    print("Area of isosceles triangle: ", area)
else:
    print("Invalid choice!")
