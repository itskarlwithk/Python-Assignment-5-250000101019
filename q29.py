with open("pointer.txt", "w") as f:
    f.write("Programming in Python is fun!")

pos = int(input("Enter starting byte position: "))

with open("pointer.txt", "r") as file:
    file.seek(pos)
    print("Content from position", pos, ":", file.read())