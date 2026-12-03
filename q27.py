with open("pointer.txt", "w") as f:
    f.write("Python File Pointer")

with open("pointer.txt", "r") as file:
    print("Initial pointer position:", file.tell())
    file.read(6)
    print("Pointer position after reading 6 characters:", file.tell())