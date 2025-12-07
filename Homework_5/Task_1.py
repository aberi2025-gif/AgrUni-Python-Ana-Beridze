import random
import math

def estimate_pi(n):
    counter = 0

    for _ in range(n):
        a = random.random()
        b = random.random()

        if math.sqrt(a * a + b * b) <= 1:
            counter += 1

    result = 4 * counter / n
    return result

n = int(input("Enter n: "))

pi_estimate = estimate_pi(n)
print(f"Calculated Value: {pi_estimate}")

#ამჩნევთ? ახსენით მიღებული შედეგი.
#რაც უფრო იზრდება n რიცხვი მით უფრო უახლოვდება გამოთვლილი სიდიდე 3.14 მნიშვნელობას.
#math.sqrt(a * a + b * b) <= 1 ალგორითმით ითვლება რამდენი წერტილი მოხვდება წრის მეოთხედ ნაწილში და რაც უფრო მეტად იზრდება
#n რიცხვი მით უფრო მეტი შემთხვევითი წერტილი ვარდება წრის მეოტხედში და 4 ზე გამრავლებით ვიღებთ 3.14
