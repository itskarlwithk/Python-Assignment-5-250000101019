with open("sample.txt", "w") as f:
    f.write("Python is a versatile and powerful programming language.")

with open("sample.txt", "r") as file:
    words = file.read().split()
    print("Total number of words:", len(words))