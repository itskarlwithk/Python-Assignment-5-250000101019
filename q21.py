with open("mode_r.txt", "w") as f:
    f.write("Reading file using 'r' mode.\n")

file = open("mode_r.txt", "r")
print("Mode:", file.mode)
print("Content:", file.read().strip())
file.close()