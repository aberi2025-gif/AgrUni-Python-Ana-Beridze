from functools import reduce

products = [
    ("Keyboard", 49.99, 3),
    ("Mouse", 19.99, 0),
    ("Monitor", 159.99, 2),
    ("USB Cable", 4.99, 10),
    ("Headphones", 89.99, 1)
]

# 1) Remove products with quantity == 0
available_products = list(filter(
    lambda item: item[2] > 0,
    products
))
print("1) Available products:")
print(available_products)

# 2) Calculate each product's total price
product_totals = list(map(
    lambda item: (item[0], item[1] * item[2]),
    available_products
))
print("\n2) Product totals (name, total_price):")
print(product_totals)

# 3) Sum all total prices using reduce
total_store_value = reduce(
    lambda acc, item: acc + item[1],
    product_totals,
    0
)
print("\n3) Total store value:", total_store_value)
