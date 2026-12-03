file = open("mode_a.txt", "a")
file.write("New line appended using 'a' mode.\n")
print("Mode:", file.mode)
file.close()