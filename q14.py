user_text = input("Enter text to save in the file: ")

with open("user_input.txt", "w") as file:
    file.write(user_text + "\n")

print("Text saved to user_input.txt.")