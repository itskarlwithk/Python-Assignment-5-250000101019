with open("sample.txt", "w") as f:
    f.write("First line\nSecond line\nThird line\nFourth line\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()

for line in reversed(lines):
    print(line.strip())