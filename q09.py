with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nC++ is fast.\nPython supports file handling.\nJava is object-oriented.\n")

search_word = input("Enter the word to search: ")

with open("sample.txt", "r") as file:
    for line in file:
        if search_word in line:
            print(line.strip())