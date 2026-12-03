with open("text_data.txt", "w") as f:
    f.write("Python Programming 101")

upper_count = 0
lower_count = 0

with open("text_data.txt", "r") as file:
    for ch in file.read():
        if ch.isupper():
            upper_count += 1
        elif ch.islower():
            lower_count += 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)