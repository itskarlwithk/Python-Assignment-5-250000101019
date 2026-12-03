with open("source.txt", "w") as src:
    src.write("This content is copied from source.txt to destination.txt.\n")

with open("source.txt", "r") as src, open("destination.txt", "w") as dst:
    dst.write(src.read())

print("File copied successfully.")