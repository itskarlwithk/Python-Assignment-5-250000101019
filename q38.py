with open("lower.txt", "w") as f:
    f.write("python file handling converts lowercase to uppercase.\n")

with open("lower.txt", "r") as src, open("upper.txt", "w") as dst:
    dst.write(src.read().upper())

with open("upper.txt", "r") as dst:
    print("Converted file content:", dst.read().strip())