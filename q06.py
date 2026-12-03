with open("sample.txt", "w") as f:
    f.write("Hello Python!\nFile handling is simple.")

with open("sample.txt", "r") as file:
    content = file.read()
    print("Total number of characters:", len(content))