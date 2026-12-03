with open("sample.txt", "w") as f:
    f.write("First line\nSecond line\nThird line\n")

with open("sample.txt", "r") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()