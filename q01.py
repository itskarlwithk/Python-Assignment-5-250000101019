with open("sample.txt", "w") as f:
    f.write("Welcome to Python File Handling.\nThis is a sample text file.")

file = open("sample.txt", "r")
print(file.read())
file.close()