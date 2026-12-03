with open("notes.txt", "w") as file:
    file.write("Initial line in the file.\n")

extra_text = input("Enter text to append: ")
with open("notes.txt", "a") as file:
    file.write(extra_text + "\n")

with open("notes.txt", "r") as file:
    print("Updated file contents:\n" + file.read())