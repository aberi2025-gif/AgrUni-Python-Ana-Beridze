while True:
    n = int(input("Enter number: "))

    if 1 <= n <= 1000:
        for i in range(1, n + 1):
            if n % i == 0:
                print(i, end=" ")
        break
    else:
        print("Please enter a natural number not greater than 1000 !")
