def can_build(str1, str2):

    s1 = str1.replace(" ", "").lower()
    s2 = str2.replace(" ", "").lower()

    def count_chars(s):
        d = {}
        for ch in s:
            d[ch] = d.get(ch, 0) + 1
        return d

    c1 = count_chars(s1)
    c2 = count_chars(s2)

    return c1 == c2


a = input("Enter first string: ")
b = input("Enter second string: ")

if can_build(a, b):
    print("YES")
else:
    print("NO")
