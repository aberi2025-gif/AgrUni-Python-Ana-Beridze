data_file = open(r"C:\Users\user\OneDrive\Desktop\data.txt", "r")
data = data_file.read()
data_file.close()

lines = data.split("\n")

small_file = open(r"C:\Users\user\OneDrive\Desktop\small.txt", "w")
high_file = open(r"C:\Users\user\OneDrive\Desktop\high.txt", "w")

for line in lines:
    if line == "":
        continue
    parts = line.split(",")
    price = float(parts[3])

    if price < 10:
        small_file.write(line + "\n")
    else:
        high_file.write(line + "\n")

small_file.close()
high_file.close()
