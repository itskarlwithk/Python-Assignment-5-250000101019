with open("sample.txt", "w") as f:
    f.write("Python Programming for Problem Solving")

with open("sample.txt", "r") as file:
    first_ten = file.read(10)
    print("First 10 characters:", first_ten)