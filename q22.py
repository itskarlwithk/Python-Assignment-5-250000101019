file = open("mode_w.txt", "w")
file.write("File opened in write ('w') mode.\n")
print("Mode:", file.mode)
file.close()