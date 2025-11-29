def shift_char_right(ch):
    if 'a' <= ch <= 'z':

        if ch == 'z':
            return 'a'
        else:

            return chr(ord(ch) + 1)
    else:
        return ch

def shift_char_left(ch):

    if 'a' <= ch <= 'z':
        if ch == 'a':
            return 'z'
        else:
            return chr(ord(ch) - 1)
    else:
        return ch

def encrypt(text):
    result = ""
    for ch in text:
        result += shift_char_right(ch)
    return result

def decrypt(text):
    result = ""
    for ch in text:
        result += shift_char_left(ch)
    return result

while True:
    action = input("Enter action (e/d): ").strip().lower()
    if action in ('e','d'):
        break
    print("Invalid action, please enter 'e' or 'd'.")

text = input("Enter text: ")

if action == 'e':
    output = encrypt(text)
else:
    output = decrypt(text)

print(output)