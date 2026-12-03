with open("mode_rplus.txt", "w") as f:
    f.write("Hello World!")

with open("mode_rplus.txt", "r+") as file:
    print("Before writing:", file.read())
    file.seek(0)
    file.write("Python")
    file.seek(0)
    print("After writing:", file.read())