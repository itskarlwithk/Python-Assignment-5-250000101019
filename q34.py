with open("text_data.txt", "w") as f:
    f.write("Python is easy. Python is powerful. I enjoy coding in Python.")

target = input("Enter word to count: ").lower()

with open("text_data.txt", "r") as file:
    words = [w.strip(".,!?;:") for w in file.read().lower().split()]
    print(f"Occurrences of '{target}':", words.count(target))