with open("text_data.txt", "w") as f:
    f.write("Python Programming Assignment")

vowels = "aeiouAEIOU"
count = 0

with open("text_data.txt", "r") as file:
    for ch in file.read():
        if ch in vowels:
            count += 1

print("Total vowels in file:", count)