with open("text_data.txt", "w") as f:
    f.write("Roll No: 250000101019 @ B.Tech!")

digits = 0
special = 0

with open("text_data.txt", "r") as file:
    for ch in file.read():
        if ch.isdigit():
            digits += 1
        elif not ch.isalpha() and not ch.isspace():
            special += 1

print("Digits:", digits)
print("Special characters:", special)