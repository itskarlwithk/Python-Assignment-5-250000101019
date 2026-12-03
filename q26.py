with open("mode_aplus.txt", "w") as f:
    f.write("Line 1\n")

with open("mode_aplus.txt", "a+") as file:
    file.write("Line 2 appended in a+ mode\n")
    file.seek(0)
    print("Full content:\n" + file.read())