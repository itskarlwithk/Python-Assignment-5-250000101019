with open("sample.txt", "w") as f:
    f.write("Line 1: Python programming\nLine 2: File handling operations\nLine 3: Using read() function")

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)