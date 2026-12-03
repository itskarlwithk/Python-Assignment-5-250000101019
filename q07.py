with open("sample.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\nLine 4\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("Total number of lines:", len(lines))