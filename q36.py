with open("text_data.txt", "w") as f:
    f.write("Python simplifies complex programming assignments efficiently")

with open("text_data.txt", "r") as file:
    words = file.read().split()

if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))