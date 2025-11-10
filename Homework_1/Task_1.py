import math
a = float(input("Enter the length of side a: "))
b = float(input("Enter the length of side b: "))
c = float(input("Enter the length of side c: "))

perimeter = a + b + c

s = perimeter / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c)) #ჰერონის ფორმულა

print(f"Perimeter of the triangle:", perimeter)
print(f"Area of the triangle:", area)
