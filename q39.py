with open("forward.txt", "w") as f:
    f.write("Python Programming")

with open("forward.txt", "r") as src, open("reversed.txt", "w") as dst:
    dst.write(src.read()[::-1])

with open("reversed.txt", "r") as dst:
    print("Reversed file content:", dst.read())