with open("text_data.txt", "w") as f:
    f.write("Data Structures and Python Programming")

word = input("Enter word to search: ")

with open("text_data.txt", "r") as file:
    words = file.read().split()
    if word in words:
        print(f"'{word}' exists in the file.")
    else:
        print(f"'{word}' does not exist in the file.")