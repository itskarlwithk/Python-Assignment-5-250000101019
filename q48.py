import os

filename = "size_demo.txt"
with open(filename, "w") as f:
    f.write("Checking existence and size in bytes.")

if os.path.exists(filename):
    print(f"'{filename}' exists.")
    print("File size (in bytes):", os.path.getsize(filename))
else:
    print(f"'{filename}' does not exist.")