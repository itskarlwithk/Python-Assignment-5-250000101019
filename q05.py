with open("sample.txt", "w") as f:
    f.write("Apple\nBanana\nCherry\nMango\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("Lines list:", lines)
    for line in lines:
        print(line.strip())