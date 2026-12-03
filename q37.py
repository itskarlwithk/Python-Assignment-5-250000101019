with open("lines_data.txt", "w") as f:
    f.write("Apple is red\nBanana is yellow\nApricot is sweet\nMango is tropical\n")

ch = input("Enter starting character: ")

with open("lines_data.txt", "r") as file:
    for line in file:
        if line.startswith(ch):
            print(line.strip())