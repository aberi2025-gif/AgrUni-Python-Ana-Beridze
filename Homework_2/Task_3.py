import random

list = []
for i in range(5):
    list.append(random.randint(1, 4))

new_list = []
for x in list:
    for i in range(x):
        new_list.append(x)

print("List -", new_list)
print("Length -", len(new_list))
