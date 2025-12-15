import json

file = open(r"C:\Users\user\OneDrive\Desktop\data.txt", "r")
lines = file.read().split("\n")
file.close()


user_max_single = {}
user_total_value = {}
product_total_amount = []

total_purchase_value = 0
total_purchase_amount = 0
purchase_count = 0


for line in lines:
    if line == "":
        continue

    user, product, amount, price = line.split(",")

    amount = int(amount)
    price = float(price)
    value = amount * price


    if user not in user_max_single:
        user_max_single[user] = amount
    else:
        if amount > user_max_single[user]:
            user_max_single[user] = amount


    if user not in user_total_value:
        user_total_value[user] = value
    else:
        user_total_value[user] += value


    found = False
    for p in product_total_amount:
        if p[0] == product:
            p[1] += amount
            found = True
            break
    if not found:
        product_total_amount.append([product, amount])

    total_purchase_value += value
    total_purchase_amount += amount
    purchase_count += 1

# --- a ---
max_amount = max(user_max_single.values())
max_single_users = []

for user in user_max_single:
    if user_max_single[user] == max_amount:
        max_single_users.append(user)

# --- b ---
max_value = max(user_total_value.values())
max_value_users = []

for user in user_total_value:
    if user_total_value[user] == max_value:
        max_value_users.append(user)

# --- c ---
average_value = total_purchase_value / purchase_count

# --- d ---
average_amount = total_purchase_amount / purchase_count

# --- e ---
max_product_amount = 0
top_products = []

for p in product_total_amount:
    if p[1] > max_product_amount:
        max_product_amount = p[1]

for p in product_total_amount:
    if p[1] == max_product_amount:
        top_products.append(p[0])

stats = {
    "max_single_purchase_users": max_single_users,
    "max_total_value_users": max_value_users,
    "average_purchase_value": average_value,
    "average_purchase_amount": average_amount,
    "top_selling_products": top_products
}


json_file = open("stats.json", "w", encoding="utf-8")
json.dump(stats, json_file, indent=4)
json_file.close()
