def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def read_number(prompt):
    while True:
        num = int(input(prompt))
        if 1 <= num <= 10000:
            return num
        else:
            print("Please enter a natural number (1 to 10000).")

a = read_number("Enter a: ")
b = read_number("Enter b: ")

result = gcd(a, b)

print(f"GCD of {a} and {b} is {result}.")
