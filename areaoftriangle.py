import math

print("1. Equilateral Triangle")
print("2. Right-angled Triangle")
print("3. Scalene Triangle")
print("4. Isosceles Triangle")

choice = int(input("Enter your choice: "))

if choice == 1:
    side = float(input("Enter the side of the triangle: "))
    area = (math.sqrt(3) / 4) * side ** 2
    print("Area of equilateral triangle:", area)

elif choice == 2:
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = 0.5 * base * height
    print("Area of right-angled triangle:", area)

elif choice == 3:
    a = float(input("Enter the first side of the triangle: "))
    b = float(input("Enter the second side of the triangle: "))
    c = float(input("Enter the third side of the triangle: "))

    if a + b <= c or a + c <= b or b + c <= a:
        print("Invalid triangle sides!")
    else:
        s = (a + b + c) / 2
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        print("Area of scalene triangle:", area)

elif choice == 4:
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = 0.5 * base * height
    print("Area of isosceles triangle:", area)

else:
    print("Invalid choice!")