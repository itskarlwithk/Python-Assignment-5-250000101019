with open("pointer.txt", "w") as f:
    f.write("ABCDEFGHIJ")

with open("pointer.txt", "r") as file:
    file.seek(4)
    print("Pointer moved to:", file.tell())
    print("Character at position 4:", file.read(1))