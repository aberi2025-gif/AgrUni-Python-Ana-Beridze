from Task_2 import gcd

def lcm(a, b):
    return a * b // gcd(a, b)

def read_number(prompt):
    while True:
        num = int(input(prompt))
        if 1 <= num <= 10000:
            return num
        else:
            print("Please enter a natural number (1 to 10000).")

a = int(input("Enter a: "))
b = int(input("Enter b: "))

result = lcm(a, b)

print(f"LCM of {a} and {b} is {result}.")
