while True:
    n = input("Enter number: ")

    if n.isdigit():
        n = int(n)
        if 1 <= n <= 100:
            fibonacci = []
            a, b = 0, 1

            for i in range(n):
                fibonacci.append(a)
                a, b = b, a + b

            print("[", end="")
            print(" ".join(str(x) for x in fibonacci), end="")
            print("]")
            break
        else:
            print("Please enter a natural number not greater than 100.")
    else:
        print("Please enter a valid integer.")