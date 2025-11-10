while True:
    year = input("შეიყვანეთ წელი: ")

    if year.isdigit() and len(year) > 0:
        year = int(year)
        if year >= 1:
            break
        else:
            print("გთხოვთ შეიყვანოთ დადებითი მთელი რიცხვი (1 ან მეტი).")
    else:
        print("გთხოვთ შეიყვანოთ ნატურალური რიცხვი!")

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("ნაკიანი წელი!")
else:
    print("არ არის ნაკიანი წელი!")